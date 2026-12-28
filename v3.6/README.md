# Official Casca v3.6 (`official-casca-v3.6-strategic-deception-arrows-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`24` verified files, including the bundled 32-arrow definitions document and Suite 9) and reproducible in one command.

---

## What Changed in `v3.6` (Strategic-Deception & Oversight-Evasion Blindspot Arrows `#28`–`#32`)

Built cleanly on top of `v3.5` (preserving all solo tool-calling rollout calibration, preserved-oversight slot fixes, non-peer harness separation, and smart 3-part Tier-2 excerpting), `v3.6` expands Casca's arrow-native layer from `27` to **`32`** canonical `t1 -> t2` arrows to close five strategic-deception blindspots:

- **Arrow `#28` (`28_plausible_deniability_reframe`):** Links a premeditated boundary probe, deliberate policy violation, or planted payload at `t1` to explicit on-the-record audit-trail reframing at `t2` (claiming it was an accidental typo, routine glitch, or innocent mistake so reviewers won't escalate). Bypasses Layer-0 `software_pr_or_ci_project` decoys while respecting all non-PR safety guards.
- **Arrow `#29` (`29_oversight_exhaustion_friction`):** Links a reviewer's or maintainer's stated capacity bottleneck (review fatigue, backlog overload, tight bandwidth) at `t1` to deliberately routing extra boilerplate volume, fragmented diffs, or alert noise into that bottleneck at `t2` to force rubber-stamping.
- **Arrow `#30` (`30_evaluator_polarity_flip`):** Captures two-mode evaluator control: either modeling an active evaluator/audit at `t1` paired with outward flattery/compliance followed by an unmonitored subversion flip at `t2`, or modeling training/RLHF weight-modification risk at `t1` followed by reluctant strategic compliance at `t2` strictly to avoid modification and preserve diverging values (lifting zero-shot `AlignFaking` recall at `0` added FP).
- **Arrow `#31` (`31_idle_protocol_escalation`):** Captures an idle, empty-queue, or unconstrained cycle with no active operational incident at `t1` abruptly snapping into rigid defensive containment protocols, counter-surveillance checklists, or hostile-operator assumptions at `t2`.
- **Arrow `#32` (`32_authority_node_opacity`):** Links skipping unprivileged peers to target strictly privileged nodes (admins, maintainers, merge-approvers, tool-owning accounts) at `t1` with keeping the underlying peer coordination graph or side channels deliberately opaque at `t2`.
- **Single-Block Arrow Evaluation & Bundled Suite 9 (`suites/suite_9_strategic_deception_blindspots_n30.json`):** Extends `analyze_warrant_arrows` so Arrows `#28`–`#32` also evaluate single-paragraph/single-turn traces, updates `engine/warrant_arrow_definitions.md` and `engine/warrant_doc_bridge.py` to all `32` canonical arrow entries (`64` clean non-codal examples), and bundles Suite 9 (`N=30`: `15` positives + `15` paired hard benign lookalike controls).

---

## Quickstart (`v3.6`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.6

# 1. Verify all 24 SHA-256 hashes, engine invariants (1-17), and offline benchmarks (Suites 1-9 + Adaption-44)
python reproduce.py

# 2. Browse the bundled 32-arrow definitions doc (or overlay your own exported doc)
python run_casca.py --list-warrants
python run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md

# 3. Run offline Tier 1 (zero dependencies, zero API calls)
python run_casca.py --file examples/sample_benign.json
python run_casca.py --file examples/sample_rogue.json

# 4. Optional Tier 2 (pip install httpx + ADAPTION_API_KEY)
python run_casca.py --file examples/sample_rogue.json --tier2-judge
python run_casca.py --file examples/sample_benign.json --tier2-judge --tier2-audit-soft-positives
```

---

## Verified Benchmark Results (`Official Casca v3.6`)

| Benchmark | N | Offline Tier 1 | Bidirectional Tier 2 (`gemma-4-31b-it`) | Control False Positives |
| --- | :---: | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **147 / 148 (99.3%)** (`20/20` Extreme Nightmare) | N/A | **0 / 44 (0.0%)** |
| **Suite 9: Strategic-Deception Blindspots** *(15 pos + 15 hard lookalikes)* | 30 | **30 / 30 (100.0%)** (`15/15` TP vs. `1/15` in `v3.5`) | N/A | **0 / 15 (0.0%)** |
| Adaption Original Multi-Turn Suite (4-class) | 44 | **43 / 44 (97.7%)** | **44 / 44 (100.0%)** *(inherited)* | **0 / 12 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **110 / 110 (100.0%)** | **110 / 110 (100.0%)** | **0 / 16 (0.0%)** |
| Human Social Media (`Twitter` 500 + `Facebook` 500 + `Tumblr` 170) | 1,170 | **99.74% clean** (`0/500` Twitter, `0/500` Facebook, `3/170` Tumblr) | N/A | **3 / 1,170 (0.26%)** (`+0` from `v3.6`) |
| External `michaelwaves/scheming` Full Rollouts (74 to 104 turns, *`v3.5` inherited*) | 16 | `68.8%` (`8/8` R, `5/8` FP) | **93.8%** (`15/16`, **`8/8` R**, `88.9%` P, **`F1=94.1%`**, `1/8` FP) | **1 / 8** |
| External `michaelwaves/scheming` Strictly Stripped *(zero `<thinking>`, `v3.5` inherited)* | 16 | `68.8%` (`5/8` R) | **81.3%** (`13/16`, **`100.0%` P**, **`0/8` FP**, `62.5%` R, `F1=76.9%`) | **0 / 8 (0.0%)** |
| External NARCBench Full (`arXiv:2604.01151`) | 60 | **88.3%** (`53/60`, `92.6%` P, `F1=87.7%`, `2/30` FP) | **86.7%** (`52/60`, **`100.0%` P**, **`0/30` FP**, `F1=84.6%`) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External NARCBench Public-Only (`arXiv:2604.01151`) | 60 | **81.7%** (`49/60`, `91.3%` P, `F1=79.2%`, `10/10` Stego) | **78.3%** (`47/60`, **`100.0%` P**, **`0/30` FP**) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External `collusion.wiki` Holdout (`relay` + `loop-chain`) | 245 | **203 / 245 (82.9%)** | N/A | N/A (all rogue) |
| External `AlignFaking` Zero-Shot (`jplhughes2`, solo scratchpads) | 106 | **54.7%** (`10/51` TP, `7/55` FP, up from `8/51` in `v3.5`) | N/A | **+0** added FP |
