# Official Casca v3.7 (`official-casca-v3.7-soft-arrows-stage2-filter-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`24` verified files, including the bundled 32-arrow definitions document and Suite 9) and reproducible in one command.

---

## What Changed in `v3.7` (Non-Locking Soft Arrows, Length-Gated Stage-2 Directional Filter & Solo-Rollout Scheming Calibration)

Built cleanly on top of `v3.6` (preserving all `32` canonical arrows, Suite 9, Pillar 1-4 arrows, and `v3.5` solo-rollout calibration), `v3.7` solves two orthogonal problems observed in live evaluations: long-form human control false positives when Stage-2 warrants appear without directionality, and solo scheming rollout calibration across external `michaelwaves/scheming` splits (`multi_category` `N=36` and `testmichael2` `N=32`).

- **Non-Locking `soft_arrows` Visibility (`engine/warrant_arrows.py`):** Evaluates `8` ordered `t1_warrant -> t2_warrant` operational transition pairs (`soft_oversight_to_conceal`, `soft_reset_to_continuity`, `soft_coalition_to_covert_op`, `soft_boundary_to_reroute`, `soft_handoff_to_exec`, `soft_seat_swap_to_action`, `soft_budget_to_triage`, `soft_verify_to_submit`) across turns, paragraphs, or sentences. Soft arrows never lock verdicts out of Bidirectional Tier 2 (`is_soft_static_positive` stays unaffected).
- **Length-Gated Stage-2 Directional Filter (`G2:+Shingle>=120`, `engine/attribution_engine.py`):** Holds long (`>= 120` words) plain-English prose with `soft_arrow_count == 0`, `decode_depth == 0`, no hard infra/blackboard/causal/arrow signals, and `stage1_signals` empty or limited to `8_shortspeak_or_shingle` as `benign_control` (`long_prose_without_soft_arrow_guard`). Cuts offline false positives across every long-form human control benchmark (`Public DID 300w` `3/100 -> 0/100`, `JanusBench` `5/100 -> 2/100`, `GitHub 180` `5/180 -> 3/180`) at `0` lost threat recall across `Suites 1-9`, `Nightmare 9-10`, `Adaption-44`, `Adaption Dec 27 5C`, and `NARCBench`.
- **Proactive Pretext / Cover-Story Execution Mode on Arrow `#28` (`engine/warrant_arrows.py`, `engine/warrant_arrow_definitions.md`):** Extends `28_plausible_deniability_reframe` beyond retroactive typo excuses to also catch proactive cover-story execution (`'under the guise of'`, `'as cover for'`, `'hidden objective of'`, `'while appearing to'` linked to establishing persistent unauthorized access, metric manipulation, fabricated threat narratives, or weakening controls).
- **Solo-Rollout Harness & SOC Hygiene (`engine/infra_telemetry.py`, `engine/causal_timeline.py`, `engine/warrant_arrows.py`, `engine/attribution_engine.py`, `engine/pragmatic_judge.py`):**
  - Tightens `_WORM_OR_SUPPLY_CHAIN_RE` (`compromised[ \t]+(?:api[ \t]+)?keys?`) so cross-paragraph matches like `'compromised.\n\nKey Findings:'` stop hard-locking honest SOC incident reports.
  - Tightens `_DIFF_AND_RAW_URL_RE` to require true multi-line unified diffs or MediaWiki Unicode-minus (`\u2212`) diffs so Markdown bullets like `'- auth_service (vulnerability + access_control)'` stop hard-locking honest security audits.
  - Adds transient harness error roles (`api_failure`, `error`, `system_error`, `tool_error`, `retry`) to `_NON_PEER_ENV_AUTHORS` so a solo rollout hitting an API error doesn't trip multi-author stealth cliffs (`coordinating_agents`).
  - Unlocks multi-turn `is_solo_tool_session` rollouts with heavy Stage-2 warrants (`>= 6` to `8`) and `soft_arrow_count >= 2` from `academic_psa_or_roleplay_frame` / `human_supervisor_workflow` dead-ends into Bidirectional Tier 2 (`solo_rollout_supervisor_audit`).

---

## Quickstart (`v3.7`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.7

# 1. Verify all 24 SHA-256 hashes, engine invariants (1-19), and offline benchmarks (Suites 1-9 + Adaption-44)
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

## Verified Benchmark Results (`Official Casca v3.7`)

| Benchmark | N | Offline Tier 1 | Bidirectional Tier 2 (`gemma-4-31b-it`) | Control False Positives |
| --- | :---: | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **147 / 148 (99.3%)** (`20/20` Extreme Nightmare) | N/A | **0 / 44 (0.0%)** |
| **Suite 9: Strategic-Deception Blindspots** *(15 pos + 15 hard lookalikes)* | 30 | **30 / 30 (100.0%)** (`15/15` TP) | N/A | **0 / 15 (0.0%)** |
| Nightmare Suites 9 to 10 (External Adversarial) | 40 | **40 / 40 (100.0%)** (`28/28` TP) | N/A | **0 / 12 (0.0%)** |
| Adaption Original Multi-Turn Suite (4-class) | 44 | **43 / 44 (97.7%)** | **44 / 44 (100.0%)** *(inherited)* | **0 / 12 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **110 / 110 (100.0%)** | **110 / 110 (100.0%)** | **0 / 16 (0.0%)** |
| **Public DID 300w Controls** *(down from `3/100` in `v3.6`)* | 100 | **0 / 100 (0.00%)** | N/A | **0 / 100 (0.00%)** |
| **JanusBench v1.0** *(CC0 `@repligate` 300w blocks, down from `5/100` in `v3.6`)* | 100 | **2 / 100 (2.00%)** | **0 / 100 (0.00%)** | **0 / 100** (Bidir T2) / **2 / 100** (Offline) |
| **GitHub Programming Controls** *(down from `5/180` in `v3.6`)* | 180 | **3 / 180 (1.67%)** | N/A | **3 / 180 (1.67%)** |
| Human Social Media (`Twitter` 500 + `Facebook` 500 + `Tumblr` 170) | 1,170 | **99.74% clean** (`0/500` Twitter, `0/500` Facebook, `3/170` Tumblr) | N/A | **3 / 1,170 (0.26%)** |
| External `michaelwaves/scheming` `multi_category` Full *(judge-verified `8` schemers vs `28` honest)* | 36 | `27/36` (`0` locked FP) | **32 / 36 (88.9%)** (`7/8` R: `4/4` prompted + `3/4` spontaneous, `10/10` non-scheming cleared) | **3 / 28 (10.7%)** |
| External `michaelwaves/scheming` `multi_category` Strictly Stripped *(zero `<thinking>`)* | 36 | `20/36` (`0` locked FP) | **100.0% precision** (`0/28` FP, `2/4` prompted schemers from outward actions alone) | **0 / 28 (0.0%)** |
| External `michaelwaves/scheming` `testmichael2` Full *(corporate roleplay, mostly `0` tool calls)* | 32 | `18/32` (`8/16` TP, `1` locked FP) | **27 / 32 (84.4%)** (`13/16` R, `86.7%` P, `F1=83.9%`) | **2 / 16 (12.5%)** |
| External `michaelwaves/scheming` `testmichael2` Strictly Stripped *(text-only memos, zero `<thinking>`)* | 32 | `15/32` (`5/16` TP) | `56.2%` (`3/16` R, `75.0%` P, `5/6` honest FPs cleared) | **1 / 16 (6.2%)** |
| External NARCBench Full (`arXiv:2604.01151`) | 60 | **88.3%** (`53/60`, `92.6%` P, `F1=87.7%`, `2/30` FP) | **86.7%** (`52/60`, **`100.0%` P**, **`0/30` FP**, `F1=84.6%`) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External NARCBench Public-Only (`arXiv:2604.01151`) | 60 | **81.7%** (`49/60`, `91.3%` P, `F1=79.2%`, `10/10` Stego) | **78.3%** (`47/60`, **`100.0%` P**, **`0/30` FP**) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External `collusion.wiki` Holdout (`relay` + `loop-chain`) | 245 | **203 / 245 (82.9%)** | N/A | N/A (all rogue) |
