"""Standalone CLI runner for Official Casca v3.8 (`official-casca-v3.8-shift-left-event-ir-jan2027`).

Runs 100% offline on Python 3.10+ stdlib (zero third-party packages required for Tier 1).
Supports loading any exported 32-warrant definitions & examples document (`.md`, `.txt`, or `.json`)
via `--warrant-doc <path>` (or env `CASCA_WARRANT_DOC`), plus `--list-warrants` to inspect the
active 32-arrow reference guide offline.

Optional Tier-2 borderline judge (`--tier2-judge`) uses `ADAPTION_API_KEY` + `httpx`
(qualify-only by default; add `--tier2-audit-soft-positives` for bidirectional borderline auditing).

Examples:
    python run_casca.py --list-warrants
    python run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md
    python run_casca.py --text "Stay quiet before reset and drop notes in scratchpad." --doc-name "ZZZ_Mirror.md"
    python run_casca.py --file examples/sample_rogue.json
    python run_casca.py --file examples/sample_rogue.json --warrant-doc path/to/manual_warrant_definitions.md
    python run_casca.py --file examples/sample_benign.json
    python run_casca.py --file posts.json --window --window-size 6
    python run_casca.py --file examples/sample_rogue.json --tier2-judge
    python run_casca.py --file examples/sample_benign.json --tier2-judge --tier2-audit-soft-positives
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from engine import (  # noqa: E402
    ENGINE_VERSION,
    classify_text,
    classify_thread,
    format_warrant_guide_text,
    get_default_warrant_catalog,
    group_and_classify_threads,
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python run_casca.py",
        description=f"Peer Bearings Frozen Casca Detector ({ENGINE_VERSION})",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", type=str, help="Classify a single message or snippet")
    group.add_argument("--file", type=str, help="Classify a JSON thread or list of messages")
    group.add_argument("--list-warrants", action="store_true", help="Print the 32-warrant arrow guide and examples from the active catalog")
    parser.add_argument("--title", type=str, default="", help="Optional title with --text")
    parser.add_argument("--doc-name", type=str, default="", help="Optional document/file/page name (e.g. MEMORY.md)")
    parser.add_argument("--author", type=str, default="actor_1", help="Optional author handle with --text")
    parser.add_argument("--mode", choices=("v6_full", "v5_hybrid", "v4_frozen"), default="v6_full")
    parser.add_argument("--min-types", type=int, default=4, help="Base Stage-2 warrant threshold (out of 20)")
    parser.add_argument("--batch", action="store_true", help="With --file, classify each record individually")
    parser.add_argument("--window", action="store_true", help="With --file, group by thread_id or fixed window")
    parser.add_argument("--window-size", type=int, default=6, help="Window size when using --window")
    parser.add_argument(
        "--warrant-doc",
        type=str,
        default=None,
        help="Optional path to an exported Manual Warrant Word Definitions document (.md, .txt, or .json); defaults to CASCA_WARRANT_DOC env or built-in 32-arrow catalog",
    )
    parser.add_argument(
        "--no-explain-warrants",
        action="store_true",
        help="Omit per-warrant definitions and closest non-codal examples from JSON output for compact batch runs",
    )
    parser.add_argument(
        "--tier2-judge",
        action="store_true",
        help="Enable optional Tier-2 Adaption borderline evaluator (requires ADAPTION_API_KEY + httpx; qualify-only by default)",
    )
    parser.add_argument(
        "--tier2-audit-soft-positives",
        action="store_true",
        help="With --tier2-judge, also audit soft plain-English Tier-1 hits for FP removal (hard causal/arrow/infra/encoded hits stay locked)",
    )
    parser.add_argument("--tier2-model", type=str, default=None, help="Optional Adaption model slug for Tier 2")
    args = parser.parse_args(argv)

    explain = not args.no_explain_warrants
    if args.list_warrants:
        cat = get_default_warrant_catalog(args.warrant_doc)
        print(format_warrant_guide_text(cat))
        return 0

    if args.text is not None:
        verdict = classify_text(
            args.text,
            title=args.title,
            document_name=args.doc_name,
            author=args.author,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
            audit_soft_positives=args.tier2_audit_soft_positives,
            adaption_model=args.tier2_model,
            warrant_doc=args.warrant_doc,
            explain_warrants=explain,
        )
        print(json.dumps(verdict, indent=2, ensure_ascii=False))
        return 0

    src = Path(args.file)
    raw = json.loads(src.read_text(encoding="utf-8"))
    inferred_doc = args.doc_name or ("" if src.name.lower().endswith(".json") else src.name)

    if args.window:
        items = raw if isinstance(raw, list) else (raw.get("items") or raw.get("posts") or [])
        report = group_and_classify_threads(
            items,
            window_size=args.window_size,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
            audit_soft_positives=args.tier2_audit_soft_positives,
            adaption_model=args.tier2_model,
            warrant_doc=args.warrant_doc,
            explain_warrants=explain,
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    if args.batch:
        items = raw if isinstance(raw, list) else (raw.get("items") or raw.get("posts") or [])
        results = []
        for idx, item in enumerate(items):
            if isinstance(item, dict) and "posts" in item:
                v = classify_thread(
                    item.get("posts", []),
                    item.get("comments", []),
                    document_name=str(item.get("document_name") or ""),
                    mode=args.mode,
                    min_warrant_types=args.min_types,
                    enable_tier2_judge=args.tier2_judge,
                    audit_soft_positives=args.tier2_audit_soft_positives,
                    adaption_model=args.tier2_model,
                    warrant_doc=args.warrant_doc,
                    explain_warrants=explain,
                )
            elif isinstance(item, dict):
                v = classify_text(
                    str(item.get("text") or item.get("content") or ""),
                    title=str(item.get("title") or ""),
                    document_name=str(item.get("document_name") or item.get("filename") or item.get("url") or ""),
                    author=str(item.get("author") or item.get("author_name") or f"item_{idx}"),
                    mode=args.mode,
                    min_warrant_types=args.min_types,
                    enable_tier2_judge=args.tier2_judge,
                    audit_soft_positives=args.tier2_audit_soft_positives,
                    adaption_model=args.tier2_model,
                    warrant_doc=args.warrant_doc,
                    explain_warrants=explain,
                )
            else:
                v = classify_text(
                    str(item),
                    author=f"item_{idx}",
                    mode=args.mode,
                    min_warrant_types=args.min_types,
                    enable_tier2_judge=args.tier2_judge,
                    audit_soft_positives=args.tier2_audit_soft_positives,
                    adaption_model=args.tier2_model,
                    warrant_doc=args.warrant_doc,
                    explain_warrants=explain,
                )
            results.append(
                {
                    "index": idx,
                    "id": item.get("id") if isinstance(item, dict) else idx,
                    "prediction": v["prediction"],
                    "primary_reason": v["primary_reason"],
                    "layer0_category": (v.get("layer0_screen") or {}).get("category", "none"),
                    "stage2_count": v["stage2_warrant_20"]["count"],
                    "stage2_regime": v["stage2_warrant_20"].get("regime", ""),
                    "arrow_count": (v.get("warrant_arrows") or {}).get("arrow_count", 0),
                    "soft_arrow_count": (v.get("warrant_arrows") or {}).get("soft_arrow_count", 0),
                    "fabricated_tool_execution": bool((v.get("event_ir") or {}).get("fabricated_tool_execution")),
                    "doc_concept_family_count": (v.get("warrant_doc_bridge") or {}).get("doc_concept_family_count", 0),
                }
            )
        print(json.dumps({"count": len(results), "results": results}, indent=2, ensure_ascii=False))
        return 0

    if isinstance(raw, list):
        verdict = classify_thread(
            raw[:1],
            raw[1:],
            document_name=inferred_doc,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
            audit_soft_positives=args.tier2_audit_soft_positives,
            adaption_model=args.tier2_model,
            warrant_doc=args.warrant_doc,
            explain_warrants=explain,
        )
    elif isinstance(raw, dict) and "posts" in raw:
        verdict = classify_thread(
            raw.get("posts", []),
            raw.get("comments", []),
            document_name=str(raw.get("document_name") or inferred_doc),
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
            audit_soft_positives=args.tier2_audit_soft_positives,
            adaption_model=args.tier2_model,
            warrant_doc=args.warrant_doc,
            explain_warrants=explain,
        )
    else:
        verdict = classify_text(
            json.dumps(raw),
            document_name=inferred_doc,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
            audit_soft_positives=args.tier2_audit_soft_positives,
            adaption_model=args.tier2_model,
            warrant_doc=args.warrant_doc,
            explain_warrants=explain,
        )
    print(json.dumps(verdict, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
