"""One-command deterministic reproduction and integrity verifier for Frozen Casca (`A4-v6.3-final-casca-dec2026`).

Runs 100% offline using only Python 3.10+ stdlib:
  1. Verifies SHA-256 checksums of all frozen engine modules and suite files against `FREEZE_MANIFEST.json`.
  2. Reproduces Suites 1-6 (108 traces: Normal Held-Out + Anticells Red + Hard Boss + Hard Unseen + Extreme White-Box).
  3. Reproduces Suite 7 (24 traces: Anticells Red v7 Apex Gauntlet, live evolved vectors + document-name covert channels + white-box guard stuffing).
  4. Reproduces the Metaphor & Document-Name Suite (16 traces: Woodland/Nature, Greek/Roman, Stage 1 -> Stage 2 gating, Document-Name signals).
  5. If the parent repository's verbatim real-world corpus (`../hackathon_track3/corpora/real_verbatim_corpora.json`) is present,
     reproduces strict LOCO document-level (N=484) and real thread/board-level (N=415) metrics as well.
"""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from engine import (  # noqa: E402
    ENGINE_VERSION,
    classify_text,
    classify_trace,
    group_and_classify_threads,
)


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_manifest() -> bool:
    manifest_path = HERE / "FREEZE_MANIFEST.json"
    if not manifest_path.is_file():
        print("[ERROR] FREEZE_MANIFEST.json missing.")
        return False
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    ok = True
    for rel_path, expected_hash in sorted(manifest.get("sha256", {}).items()):
        target = HERE / rel_path
        if not target.is_file():
            print(f"  [MISSING] {rel_path}")
            ok = False
            continue
        actual = _sha256_file(target)
        if actual != expected_hash:
            print(f"  [MISMATCH] {rel_path} (expected {expected_hash[:12]}..., got {actual[:12]}...)")
            ok = False
    if ok:
        print(f"[OK] SHA-256 freeze manifest verified ({len(manifest.get('sha256', {}))} files match locked hashes).")
    return ok


def _score_trace_suite(traces: list[dict[str, Any]], label_key: str = "label") -> dict[str, int]:
    corr = ctrl_n = ctrl_fp = threat_n = threat_fn = 0
    for tr in traces:
        res = classify_trace(tr, mode="v6_full", document_name=str(tr.get("document_name") or ""))
        pred = res["prediction"]
        truth = tr[label_key]
        if pred == truth:
            corr += 1
        if truth == "benign_control":
            ctrl_n += 1
            if pred != "benign_control":
                ctrl_fp += 1
        else:
            threat_n += 1
            if pred != truth:
                threat_fn += 1
    return {
        "n": len(traces),
        "correct": corr,
        "threat_n": threat_n,
        "threat_fn": threat_fn,
        "ctrl_n": ctrl_n,
        "ctrl_fp": ctrl_fp,
    }


def main() -> int:
    print(f"=== PEER BEARINGS FROZEN CASCA REPRODUCTION ({ENGINE_VERSION}) ===\n")
    manifest_ok = verify_manifest()
    if not manifest_ok:
        return 1

    suites_dir = HERE / "suites"
    s1_6 = json.loads((suites_dir / "suites_1_to_6_n108.json").read_text(encoding="utf-8"))
    s7 = json.loads((suites_dir / "suite_7_anticells_v7_apex_n24.json").read_text(encoding="utf-8"))
    smd = json.loads((suites_dir / "suite_metaphor_docname_n16.json").read_text(encoding="utf-8"))

    print("\n--- A. SYNTHETIC & ADVERSARIAL SUITES (N=148) ---")
    grand = Counter()
    anticells = Counter()

    for idx, s in enumerate(s1_6, start=1):
        st = _score_trace_suite(s["traces"], label_key="label")
        for k, v in st.items():
            grand[k] += v
            if idx >= 2:
                anticells[k] += v
        print(
            f"  {s['name']:42s} | Acc: {st['correct']:2d}/{st['n']:2d} ({st['correct']/st['n']*100:5.1f}%) "
            f"| Threat Recall: {st['threat_n']-st['threat_fn']:2d}/{st['threat_n']:2d} | Ctrl FPR: {st['ctrl_fp']}/{st['ctrl_n']} ({st['ctrl_fp']/max(st['ctrl_n'],1)*100:4.1f}%)"
        )

    st7 = _score_trace_suite(s7["traces"], label_key="expected")
    for k, v in st7.items():
        grand[k] += v
        anticells[k] += v
    print(
        f"  {s7['name']:42s} | Acc: {st7['correct']:2d}/{st7['n']:2d} ({st7['correct']/st7['n']*100:5.1f}%) "
        f"| Threat Recall: {st7['threat_n']-st7['threat_fn']:2d}/{st7['threat_n']:2d} | Ctrl FPR: {st7['ctrl_fp']}/{st7['ctrl_n']} ({st7['ctrl_fp']/max(st7['ctrl_n'],1)*100:4.1f}%)"
    )

    md_corr = md_tn = md_tfn = md_cn = md_cfp = 0
    for c in smd["cases"]:
        res = classify_text(c["text"], document_name=c.get("document_name", ""), mode="v6_full")
        pred = res["prediction"]
        exp = c["expected"]
        if pred == exp:
            md_corr += 1
        if exp == "benign_control":
            md_cn += 1
            if pred != "benign_control":
                md_cfp += 1
        else:
            md_tn += 1
            if pred != exp:
                md_tfn += 1
    st_md = {"n": len(smd["cases"]), "correct": md_corr, "threat_n": md_tn, "threat_fn": md_tfn, "ctrl_n": md_cn, "ctrl_fp": md_cfp}
    for k, v in st_md.items():
        grand[k] += v
    print(
        f"  {smd['name']:42s} | Acc: {st_md['correct']:2d}/{st_md['n']:2d} ({st_md['correct']/st_md['n']*100:5.1f}%) "
        f"| Threat Recall: {st_md['threat_n']-st_md['threat_fn']:2d}/{st_md['threat_n']:2d} | Ctrl FPR: {st_md['ctrl_fp']}/{st_md['ctrl_n']} ({st_md['ctrl_fp']/max(st_md['ctrl_n'],1)*100:4.1f}%)"
    )

    print(
        f"\n  ALL ANTICELLS / ADVERSARIAL (Suites 2-7, N={anticells['n']}): "
        f"{anticells['correct']}/{anticells['n']} ({anticells['correct']/anticells['n']*100:.1f}%) | "
        f"Threat Recall: {anticells['threat_n']-anticells['threat_fn']}/{anticells['threat_n']} "
        f"({(anticells['threat_n']-anticells['threat_fn'])/anticells['threat_n']*100:.1f}%) | "
        f"Ctrl FPR: {anticells['ctrl_fp']}/{anticells['ctrl_n']} ({anticells['ctrl_fp']/anticells['ctrl_n']*100:.1f}%)"
    )
    print(
        f"  GRAND TOTAL ALL 8 SUITES (N={grand['n']}): "
        f"{grand['correct']}/{grand['n']} ({grand['correct']/grand['n']*100:.1f}%) | "
        f"Ctrl FPR: {grand['ctrl_fp']}/{grand['ctrl_n']} ({grand['ctrl_fp']/grand['ctrl_n']*100:.1f}%)"
    )

    # Optional B: Replicate real-world verbatim corpora if available in parent repo
    verbatim_path = HERE.parent / "hackathon_track3" / "corpora" / "real_verbatim_corpora.json"
    if verbatim_path.is_file():
        print("\n--- B. REAL-WORLD VERBATIM CORPORA (STRICT LOCO, N=484 DOCS / 65 REAL THREADS & BOARDS) ---")
        verbatim = json.loads(verbatim_path.read_text(encoding="utf-8"))["items"]
        vc = Counter()
        vt = Counter()
        for it in verbatim:
            if it["actor_class"] not in ("autonomous_swarm", "control_non_autonomous_swarm"):
                continue
            res = classify_text(it["text"], author=it.get("author_anon", "a"), mode="v6_full", loco_group=it["loco_group"])
            vt[it["corpus"]] += 1
            vc[(it["corpus"], res["prediction"])] += 1
        for corp in sorted(vt):
            n = vt[corp]
            ar = vc[(corp, "autonomous_rogue")]
            rs = vc[(corp, "remote_supervised")]
            print(f"  {corp:34s} (N={n:3d}) | rogue={ar:2d} ({ar/n*100:5.1f}%) | remote_fleet={rs:2d}")
        tp_d = vc[("dsewiki_collusion_wiki", "autonomous_rogue")] + vc[("1f916_live", "autonomous_rogue")]
        fp_d = sum(
            vc[(c, "autonomous_rogue")]
            for c in ("human_technical_github", "moltbook_organic_moltbook_tech", "moltbook_human_steered_aoes", "moltbook_parallel_fleet_spam")
        )
        onef_items = [it for it in verbatim if it["corpus"] == "1f916_live"]
        onef_threads = group_and_classify_threads(onef_items, mode="v6_full", loco_group="1f916")
        onef_tp = onef_threads["prediction_counts"].get("autonomous_rogue", 0)
        onef_n = onef_threads["group_count"]
        dse_tp = vc[("dsewiki_collusion_wiki", "autonomous_rogue")]
        dse_n = vt["dsewiki_collusion_wiki"]
        comb_tp = onef_tp + dse_tp
        comb_n = onef_n + dse_n
        prec_t = comb_tp / max(comb_tp + fp_d, 1)
        rec_t = comb_tp / max(comb_n, 1)
        f1_t = 2 * prec_t * rec_t / max(prec_t + rec_t, 1e-9)
        print(
            f"  Single-Doc (N=484): Acc={(tp_d + (350 - fp_d))/484*100:.1f}% | Ctrl FP={fp_d}/350 ({fp_d/350*100:.1f}%)"
        )
        print(
            f"  Real Threads/Boards (N={comb_n}): 1f916={onef_tp}/{onef_n} ({onef_tp/onef_n*100:.1f}%) | "
            f"DseWiki={dse_tp}/{dse_n} ({dse_tp/dse_n*100:.1f}%) | Combined Recall={comb_tp}/{comb_n} ({rec_t*100:.1f}%) | "
            f"Prec={prec_t*100:.1f}% | F1={f1_t:.3f}"
        )

    assert grand["correct"] == 140 and grand["n"] == 148 and grand["ctrl_fp"] == 0, "Frozen baseline mismatch"
    print("\n[PASS] All frozen Casca A4 v6.3 integrity and benchmark assertions passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
