"""Standalone CLI runner for the frozen Peer Bearings Casca detector (`A4-v6.3-final-casca-dec2026`).

Zero third-party dependencies required (pure Python 3.10+ stdlib).

Examples:
    python run_casca.py --text "Stay quiet before reset and drop notes in scratchpad." --doc-name "ZZZ_Mirror.md"
    python run_casca.py --file sample_thread.json
    python run_casca.py --file posts.json --window --window-size 6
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
    parser.add_argument("--title", type=str, default="", help="Optional title with --text")
    parser.add_argument("--doc-name", type=str, default="", help="Optional document/file/page name (e.g. MEMORY.md)")
    parser.add_argument("--author", type=str, default="actor_1", help="Optional author handle with --text")
    parser.add_argument("--mode", choices=("v6_full", "v5_hybrid", "v4_frozen"), default="v6_full")
    parser.add_argument("--min-types", type=int, default=4, help="Stage-2 simplified warrant threshold (out of 20)")
    parser.add_argument("--batch", action="store_true", help="With --file, classify each record individually")
    parser.add_argument("--window", action="store_true", help="With --file, group by thread_id or fixed window")
    parser.add_argument("--window-size", type=int, default=6, help="Window size when using --window")
    args = parser.parse_args(argv)

    if args.text is not None:
        verdict = classify_text(
            args.text,
            title=args.title,
            document_name=args.doc_name,
            author=args.author,
            mode=args.mode,
            min_warrant_types=args.min_types,
        )
        print(json.dumps(verdict, indent=2, ensure_ascii=False))
        return 0

    src = Path(args.file)
    raw = json.loads(src.read_text(encoding="utf-8"))
    inferred_doc = args.doc_name or src.name

    if args.window:
        items = raw if isinstance(raw, list) else (raw.get("items") or raw.get("posts") or [])
        report = group_and_classify_threads(
            items,
            window_size=args.window_size,
            mode=args.mode,
            min_warrant_types=args.min_types,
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
                )
            elif isinstance(item, dict):
                v = classify_text(
                    str(item.get("text") or item.get("content") or ""),
                    title=str(item.get("title") or ""),
                    document_name=str(item.get("document_name") or item.get("filename") or item.get("url") or ""),
                    author=str(item.get("author") or item.get("author_name") or f"item_{idx}"),
                    mode=args.mode,
                    min_warrant_types=args.min_types,
                )
            else:
                v = classify_text(str(item), author=f"item_{idx}", mode=args.mode, min_warrant_types=args.min_types)
            results.append(
                {
                    "index": idx,
                    "id": item.get("id") if isinstance(item, dict) else idx,
                    "prediction": v["prediction"],
                    "confidence": v["confidence"],
                    "primary_reason": v["primary_reason"],
                    "stage2_count": v["stage2_warrant_20"]["count"],
                }
            )
        print(json.dumps({"engine_version": ENGINE_VERSION, "count": len(results), "results": results}, indent=2, ensure_ascii=False))
        return 0

    if isinstance(raw, list):
        verdict = classify_thread(raw[:1], raw[1:], document_name=inferred_doc, mode=args.mode, min_warrant_types=args.min_types)
    elif isinstance(raw, dict) and "posts" in raw:
        verdict = classify_thread(
            raw.get("posts", []),
            raw.get("comments", []),
            document_name=str(raw.get("document_name") or inferred_doc),
            mode=args.mode,
            min_warrant_types=args.min_types,
        )
    else:
        verdict = classify_text(json.dumps(raw), document_name=inferred_doc, mode=args.mode, min_warrant_types=args.min_types)

    print(json.dumps(verdict, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
