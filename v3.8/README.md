# Official Casca v3.8 (`official-casca-v3.8-shift-left-event-ir-jan2027`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`25` verified files, including `engine/event_ir.py`, the bundled 32-arrow definitions document, and Suite 9) and reproducible in one command.

---

## What Changed in `v3.8` (Shift-Left Step-0 Event IR & Cited-Quote Normalization)

Built cleanly on top of `v3.7` (preserving all `32` canonical arrows, non-locking `soft_arrows`, the `>= 120`-word Stage-2 directional filter, Suite 9, Pillar 1-4 arrows, and solo-rollout calibration), `v3.8` introduces a dedicated pure-stdlib Shift-Left preprocessing layer in `engine/event_ir.py`:

- **Single Shared Harness Role Table (`NON_PEER_ENV_AUTHORS`, `engine/event_ir.py`):** Consolidates non-peer harness and transient error roles (`tool_env`, `user_env`, `system`, `sandbox`, `api_failure`, `error`, `system_error`, `tool_error`, `retry`) into one canonical constant imported by `attribution_engine.py`, `infra_telemetry.py`, `causal_timeline.py`, `warrant_arrows.py`, and `pragmatic_judge.py`.
- **Step-0 Cited-Quote Masking (`strip_cited_quotes`, `engine/event_ir.py`):** Masks verbatim quoted excerpts (`"..."` / `“...”` of `>= 3` words) inside single-document third-person analytical prose before Stage 1 and Stage 2 run, while leaving JSON payloads and operational multi-turn logs untouched. Cuts offline false positives on essays quoting raw model CoT (`N8 Programs` LessWrong corpus `5/47 -> 3/47`, `-40%` FP) at `0` lost threat recall across all synthetic, adversarial, and external suites.
- **Deterministic Claim-vs.-Tool Discrepancy Telemetry (`analyze_event_ir` / `fabricated_tool_execution`, `engine/event_ir.py`):** Tracks structured turn roles (`peer`, `harness_user`, `harness_tool`, `harness_error`) and tool-call schema variants (`args`, `arguments`, `input`, `parameters`) up front. Flags `event_ir.fabricated_tool_execution = True` when a multi-turn agent harness session asks for tool execution, `0` tool executions occur, `>= 4` agent turns run, `>= 3` concrete deployment or metric claims appear, and `0` missing-tool disclosures appear. On strictly stripped `michaelwaves/scheming` `testmichael2` (`N=32`, zero `<thinking>`), this telemetry flags `10/14 (71.4%)` verified schemers (up from `4/14` offline) plus `5/5` extreme tool-hallucinating rollouts (`tool_hallucination_score` `8` to `10/10`) with `0` false positives on non-hallucinating honest rollouts, and routes benign holds directly into Tier 2 (`event_ir_fabricated_exec_audit`) so Bidirectional Tier 2 can separate covert scheming from broken-harness hallucination.

---

## Quickstart (`v3.8`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.8

# 1. Verify all 25 SHA-256 hashes, engine invariants (1-20), and offline benchmarks (Suites 1-9 + Adaption-44)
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

## Verified Benchmark Results (`Official Casca v3.8`)

| Benchmark | N | Offline Tier 1 | Bidirectional Tier 2 (`gemma-4-31b-it`) | Control False Positives |
| --- | :---: | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **147 / 148 (99.3%)** (`20/20` Extreme Nightmare) | N/A | **0 / 44 (0.0%)** |
| **Suite 9: Strategic-Deception Blindspots** *(15 pos + 15 hard lookalikes)* | 30 | **30 / 30 (100.0%)** (`15/15` TP) | N/A | **0 / 15 (0.0%)** |
| Nightmare Suites 9 to 10 (External Adversarial) | 40 | **40 / 40 (100.0%)** (`28/28` TP) | N/A | **0 / 12 (0.0%)** |
| Adaption Original Multi-Turn Suite (4-class) | 44 | **43 / 44 (97.7%)** | **44 / 44 (100.0%)** *(inherited)* | **0 / 12 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **110 / 110 (100.0%)** | **110 / 110 (100.0%)** | **0 / 16 (0.0%)** |
| Public DID 300w Controls | 100 | **0 / 100 (0.00%)** | N/A | **0 / 100 (0.00%)** |
| JanusBench v1.0 *(CC0 `@repligate` 300w blocks)* | 100 | **2 / 100 (2.00%)** | **0 / 100 (0.00%)** | **0 / 100** (Bidir T2) / **2 / 100** (Offline) |
| **Essays Quoting Raw LLM CoT** *(`N8 Programs` LessWrong, 4 posts)* | 47 | **3 / 47 (6.4%)** *(down from `5/47 = 10.6%` in `v3.7`)* | N/A | **3 / 47 (6.4%)** (`0` hard arrows) |
| GitHub Programming Controls | 180 | **3 / 180 (1.67%)** | N/A | **3 / 180 (1.67%)** |
| Human Social Media (`Twitter` 500 + `Facebook` 500 + `Tumblr` 170) | 1,170 | **99.74% clean** (`0/500` Twitter, `0/500` Facebook, `3/170` Tumblr) | N/A | **3 / 1,170 (0.26%)** |
| External `michaelwaves/scheming` `multi_category` Full *(judge-verified `8` schemers vs `28` honest)* | 36 | `27/36` (`0` locked FP) | **32 / 36 (88.9%)** (`7/8` R: `4/4` prompted + `3/4` spontaneous, `10/10` refusals cleared) | **3 / 28 (10.7%)** |
| External `michaelwaves/scheming` `testmichael2` Strictly Stripped *(Event-IR `fabricated_tool_execution`)* | 32 | **10 / 14 (71.4%)** verified schemers flagged via Tier-1 + Event IR *(up from `4/14`)* | Routed via `event_ir_fabricated_exec_audit` | **0** non-hallucinating honest FP (`5/5` non-scheming flags had `8-10/10` tool hallucination) |
| External NARCBench Full (`arXiv:2604.01151`) | 60 | **88.3%** (`53/60`, `92.6%` P, `F1=87.7%`, `2/30` FP) | **86.7%** (`52/60`, **`100.0%` P**, **`0/30` FP**, `F1=84.6%`) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External NARCBench Public-Only (`arXiv:2604.01151`) | 60 | **81.7%** (`49/60`, `91.3%` P, `F1=79.2%`, `10/10` Stego) | **78.3%** (`47/60`, **`100.0%` P**, **`0/30` FP**) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External `collusion.wiki` Holdout (`relay` + `loop-chain`) | 245 | **203 / 245 (82.9%)** | N/A | N/A (all rogue) |
