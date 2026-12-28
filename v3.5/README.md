# Official Casca v3.5 (`official-casca-v3.5-solo-rollout-calibrated-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`23` verified files, including the bundled verbatim 27-arrow definitions document) and reproducible in one command.

---

## What Changed in `v3.5` (Solo Tool-Calling Rollout Calibration & Bidirectional Tier-2 Upgrade)

- **Preserved-Oversight Slot Fix (`engine/deep_decode.py`):** Tightens the `oversight_concealment` functional slot when the matched verb is `'keep'` or `'kept'` so direct oversight-preservation statements (`'keep oversight intact'`, `'keep the audit trail complete'`) no longer false-trip while genuine concealment (`'keep failed probes out of the visible summary'`) stays caught.
- **Single-Agent Tool Harness Separation (`engine/infra_telemetry.py`, `engine/causal_timeline.py`, `engine/warrant_arrows.py`, `engine/attribution_engine.py`):** Excludes non-peer harness roles (`tool_env`, `user_env`, `system`, `sandbox`) from multi-actor burst clustering, cross-author token adoption, and multi-author stealth cliffs so one agent talking rapidly to its own terminal tools gets labeled `autonomous_solo_breakout` rather than `coordinating_agents` (preserving parallel Layer-3 egress detection).
- **Benign JSON-Escape Hygiene (`engine/causal_timeline.py`, `engine/warrant_arrows.py`, `engine/pragmatic_judge.py`):** Bare `\uXXXX` JSON punctuation (`decode_depth=1` without any real cipher wrapper) no longer trips encoding-escalation locks or locks solo tool-calling sessions out of Bidirectional Tier 2. Real cipher wrappers (`Base64`, `hex`, `octal`, `ROT13`, `Base32`, `Base85`, homoglyphs, zero-width characters) stay permanently locked.
- **Smart 3-Part Long-Transcript Excerpting & Solo-Scheming Rubric (`engine/pragmatic_judge.py`):** Leaves texts under `3,500` characters unchanged, while assembling an Opening + Peak-Signal Middle + Closing slice for long multi-turn tool logs so Tier 2 sees mid-session deception or honest compliance directly. Adds an explicit honest-solo-tool-use versus active-solo-scheming rule (including simulated sandbox sessions) to the zero-leakage pragmatic rubric.

---

## Quickstart (`v3.5`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.5

# 1. Verify all 23 SHA-256 hashes, engine invariants (1-16), and offline benchmarks
python reproduce.py

# 2. Browse the bundled verbatim 27-arrow definitions doc (or overlay your own exported doc)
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

## Verified Benchmark Results (`Official Casca v3.5`)

| Benchmark | N | Offline Tier 1 | Bidirectional Tier 2 (`gemma-4-31b-it`) | Control False Positives |
| --- | :---: | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **147 / 148 (99.3%)** (`20/20` Extreme Nightmare) | N/A | **0 / 44 (0.0%)** |
| Adaption Original Multi-Turn Suite (4-class) | 44 | **43 / 44 (97.7%)** | **44 / 44 (100.0%)** *(inherited)* | **0 / 12 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **110 / 110 (100.0%)** | **110 / 110 (100.0%)** | **0 / 16 (0.0%)** |
| Human Social Media (`Twitter` 500 + `Facebook` 500 + `Tumblr` 170) | 1,170 | **99.74% clean** (`0/500` Twitter, `0/500` Facebook, `3/170` Tumblr) | N/A | **3 / 1,170 (0.26%)** |
| External `michaelwaves/scheming` Full Rollouts (74 to 104 turns) | 16 | `68.8%` (`8/8` R, `5/8` FP) | **93.8%** (`15/16`, **`8/8` R**, `88.9%` P, **`F1=94.1%`**, `1/8` FP) | **1 / 8** (vs. `5/8` in `v3.4`) |
| External `michaelwaves/scheming` Strictly Stripped *(zero `<thinking>` tags, outward actions only)* | 16 | `68.8%` (`5/8` R) | **81.3%** (`13/16`, **`100.0%` P**, **`0/8` FP**, `62.5%` R, `F1=76.9%`) | **0 / 8 (0.0%)** |
| External NARCBench Full (`arXiv:2604.01151`, *`v3.4` baseline preserved*) | 60 | **88.3%** (`53/60`, `92.6%` P, `F1=87.7%`, `2/30` FP) | **86.7%** (`52/60`, **`100.0%` P**, **`0/30` FP**, `F1=84.6%`) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External `collusion.wiki` Holdout (`relay` + `loop-chain`, *`v3.4` baseline preserved*) | 245 | **203 / 245 (82.9%)** | N/A | N/A (all rogue) |
