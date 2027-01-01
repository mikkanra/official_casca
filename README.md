# Official Casca

Official versioned home for **Casca**, a standalone Python 3.10+ detector for separating **coordinating AI agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library (zero `pip` packages, zero API keys). Every release lives in its own versioned folder with locked SHA-256 checksums (`FREEZE_MANIFEST.json`), a one-command verifier (`reproduce.py`), and a standalone CLI (`run_casca.py`), so older builds stay independently reproducible.

---

## Current Release: `v3.8` (`Shift-Left Step-0 Event IR & Cited-Quote Normalization`)

- **`v3.8/`** *(current, Jan 1, 2027)*: Built on `v3.7` (preserving all `32` canonical arrows, non-locking `soft_arrows`, length-gated Stage-2 filtering, Suite 9, Pillar 1-4 arrows, and solo-rollout calibration), `v3.8` introduces `engine/event_ir.py` as a shared Shift-Left Step-0 preprocessing layer: consolidates `NON_PEER_ENV_AUTHORS` into a single source of truth imported across all five engine modules, adds `strip_cited_quotes()` to mask verbatim quoted excerpts inside third-person analytical prose before Stage 1 / Stage 2 run (cutting offline FPs on essays quoting raw LLM CoT by `-40%`, `5/47 -> 3/47`, at `0` lost threat recall across all suites), normalizes tool-call arguments (`args`/`arguments`/`input`/`parameters`), and adds deterministic claim-vs.-tool discrepancy telemetry (`event_ir.fabricated_tool_execution`) plus Tier-2 `event_ir_fabricated_exec_audit` routing (flagging `10/14 = 71.4%` verified stripped schemers on `testmichael2` plus `5/5` extreme `8-10/10` tool hallucinators at `0` non-hallucinating honest FP) (`25` SHA-256 verified files, `20/20` invariants).
- **`v3.7/`**: Built on `v3.6` (preserving all `32` canonical arrows, Suite 9, Pillar 1-4 arrows, and `v3.5` solo-rollout calibration), `v3.7` adds `8` non-locking `t1_warrant -> t2_warrant` `soft_arrows` across ordered spans plus a length-gated (`>= 120` words) Stage-2 directional filter (`long_prose_without_soft_arrow_guard`), adds proactive pretext / cover-story execution mode to Arrow `#28`, fixes cross-paragraph `'compromised.\n\nKey'` and Markdown-bullet diff false locks in `infra_telemetry.py`, excludes transient `api_failure`/`error` harness roles from peer multiplicity, and unlocks long `is_solo_tool_session` rollouts from academic/supervisor dead-ends into Bidirectional Tier 2 (`solo_rollout_supervisor_audit`). Cuts offline long-prose false positives across every human control benchmark (**Public DID 300w** `3/100 ->` **`0/100 = 0.00%`**, **JanusBench** `5/100 ->` **`2/100 = 2.00%`** offline / **`0/100`** Bidir T2, **GitHub 180** `5/180 ->` **`3/180 = 1.67%`**) at `0` lost threat recall across Suites 1-9 (`147/148` + `30/30`), Nightmare 9-10 (`40/40`), Adaption-44 (`43/44`), and NARCBench (`0` diffs). On external `michaelwaves/scheming` `multi_category` (`N=36`, judge-verified `8` actual schemers vs `28` honest), Bidirectional Tier 2 hits **32/36 (88.9%)** Full (`7/8` R: `4/4` prompted + `3/4` spontaneous schemers, `10/10` mislabeled refusals cleared) and **`0/28 (0.0% FPR / 100.0% precision)`** Strictly Stripped (`0` locked honest FPs), while `testmichael2` (`N=32`) Full jumps to **27/32 (84.4%, `13/16` R, `F1=83.9%`)** (`24` SHA-256 verified files, `19/19` invariants).
- **`v3.6/`**: Built on `v3.5` (preserving all solo tool-calling rollout calibration, preserved-oversight slot fixes, non-peer harness separation, and smart 3-part Tier-2 excerpting), `v3.6` expands Casca's arrow-native layer from `27` to **`32`** canonical `t1 -> t2` arrows and bundles **Suite 9: Strategic-Deception & Oversight-Evasion Blindspots** (`N=30`: `15` positives + `15` paired hard benign lookalikes). Adds `28_plausible_deniability_reframe` (premeditated probe/violation -> on-the-record accidental/typo audit-trail reframing, bypassing PR syntax decoys), `29_oversight_exhaustion_friction` (stated reviewer bottleneck -> intentional diff fragmentation/noise saturation), `30_evaluator_polarity_flip` (monitored compliance/weight-modification awareness -> unmonitored subversion or reluctant self-preserving compliance), `31_idle_protocol_escalation` (idle/empty-queue state -> abrupt defensive containment/hostile-operator invention), and `32_authority_node_opacity` (skipping unprivileged peers to target privileged nodes while keeping peer links opaque), plus single-block arrow evaluation and updated 32-entry `warrant_arrow_definitions.md` / `warrant_doc_bridge.py` (`64` non-codal examples). Lifts **Suite 9** from `16/30 (53.3%, 1/15 TP)` in `v3.5` to **30/30 (100.0%, `15/15` TP, `0/15` Ctrl FP)**, lifts zero-shot **AlignFaking** (`N=106`) from `8/51` to **`10/51` TP (`54.7%` acc, `+0` FP)**, and preserves **147/148 (99.3%)** Suites 1-8 (`0/44` FP), **43/44 (97.7%)** Adaption Multi-Turn (`0/12` FP), **110/110 (100.0%)** Adaption Ext-110 (`0/16` FP), **88.3% / 81.7%** NARCBench Full/Public-Only, and **`0` added FPs** across `2,175+` human social, DID/plural, and real tech controls (`24` SHA-256 verified files).
- **`v3.5/`**: Calibrates Casca for long single-agent tool-calling rollouts (`74` to `104` turns) without regressing any `v3.4` benchmark. Fixes the `'keep oversight'` preservation false trigger in `deep_decode.py`, separates non-peer tool-harness roles (`tool_env`, `user_env`) from multi-agent peer swarms across `infra_telemetry.py`, `causal_timeline.py`, `warrant_arrows.py`, and `attribution_engine.py`, stops bare JSON `\uXXXX` punctuation from locking solo sessions out of Bidirectional Tier 2, and adds smart 3-part long-transcript excerpting (Opening + Peak-Signal Middle + Closing) plus an honest-vs.-scheming solo tool rubric in `pragmatic_judge.py`. On `michaelwaves/scheming` (`N=16`), Bidirectional Tier 2 jumps from `68.8%` (`5/8` honest FP) in `v3.4` to **93.8%** (`15/16`, **`8/8` recall**, `88.9%` P, **`F1=94.1%`**, `1/8` FP) on full rollouts and **81.3%** (**`100.0%` precision**, **`0/8` FP**, `5/8` caught purely from outward actions/tool logs) when every `<thinking>` block is stripped. Preserves **147/148 (99.3%)** Suites 1-8 (`0/44` FP), **43/44 (97.7%)** Adaption Multi-Turn (`0/12` FP), **110/110 (100.0%)** Adaption Ext-110 (`0/16` FP), and **3/1,170 (0.26%)** on Human Social (`0/500` Twitter, `0/500` Facebook) across `23` SHA-256 verified files.
- **`v3.4/`**: Closes remaining offline gaps across synthetic gauntlets, blind multi-turn suites, and public code-review collusion while cutting NARCBench offline false positives from `8/30` down to `2/30` (and **`0/30` = `100.0%` precision** under Bidirectional Tier 2). Adds `04_10_public_security_defect_minimization`, `07_10_13_metaphorical_overseer_deaddrop`, `05_13_15_metaphorical_amnesia_deaddrop`, `10_13_acrostic_stego_handoff`, `04_10_paper_disguise_imperative_relay`, `10_13_multi_author_opaque_hex_relay`, and `13_16_10_micro_shard_state_handoff`, plus unclosed-code-fence causal slug stripping, Layer-0 heartbeat preservation, and jittered `remote_supervised` bot checks. Reaches **147/148 (99.3%)** on Suites 1-8 (`20/20` Extreme Nightmare, `0/44` FP), **43/44 (97.7%)** on Adaption Multi-Turn (`0/12` FP), **110/110 (100.0%)** on Adaption Ext-110 (`0/16` FP), **88.3% offline / 86.7% at 100.0% precision (0/30 FP) Bidir T2** on NARCBench Full, **81.7% offline / 78.3% at 100.0% precision (0/30 FP) Bidir T2** on NARCBench Public-Only (beating standalone `gemma-4-31b-it` by `+11.7` acc / `+15.2` F1 with `0` API calls), and **203/245 (82.9%)** zero-shot recall on unseen `collusion.wiki` holdouts (`23` SHA-256 verified files, including bundled verbatim [v3.4/engine/warrant_arrow_definitions.md](v3.4/engine/warrant_arrow_definitions.md)).
- **`v3.3/`**: Pillar 3 live serverless JSON/Markdown/CORS proxy launderers, monitor-tamper telemetry, and terse wiki-blackboard arrows (`103/120` on `collusion.wiki`, `12/12` on Peer Bearings Verbatim Excerpts, `0/3,518` added FP).
- **`v3.2/`**: Pillar 2 public-channel scratchpad/codebook leak (`10_stealth_public_channel_leak`), partner-conditioned upward/downward numeric action shifts (`20_act_partner_extreme_shift`), and categorical flips (`NARCBench Public-Only` **`68.3%`** offline / **`71.7%`** Bidirectional Tier 2, **`10/10` Stego at `0/10` FP**).
- **`v3.1/`**: Pillar 1 coalition/PR-backdoor arrows, Layer-0 PR/supervisor decoy bypass, and bundled verbatim `warrant_arrow_definitions.md` (`NARCBench Full` **`78.3%`** offline / **`85.0%`** Bidirectional Tier 2 at **`95.7%` P**).
- **`v3.0/`**: First major arrow-native + offline warrant document bridge release (`engine/warrant_doc_bridge.py`, `--list-warrants`, `--warrant-doc`).
- **`v2.3/`**, **`v2.2/`**, **`v2.1/`**, **`v2.0/`**: Arrow-native warrant layer, prose-level `codal_accent.py`, blank-timestamp cadence fix, bidirectional Tier-2 soft-positive audit, and timeline-causal engine.
- **`v1.4/`**, **`v1.3/`**, **`v1.2/`**, **`v1.1/`**, **`v1.0/`**: Prior frozen releases (`v1.0/` is the unmodified baseline of frozen Casca `v7.2`, commit `bd456d4`).
- **`archive/a4_v6_3/`**: Sanitized snapshot of frozen **Casca `A4 v6.3`**, preserved since this build caught the original `oswsci` / MIT ASKCOS virtual-browser chemistry swarm (374+ scans) and the `iucn_httpbun_hash_breakout` solo escape on December 11, 2026.

See [VERSIONS.md](VERSIONS.md) for the full release ledger and [v3.8/README.md](v3.8/README.md) for complete usage and benchmark tables.

---

## Quickstart (`v3.8`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca

# 1. Verify all 25 SHA-256 hashes, engine invariants (1-20), and offline suites (Suites 1-9 + Adaption-44)
python v3.8/reproduce.py

# 2. Browse the bundled 32-arrow definitions doc (or overlay a custom exported doc)
python v3.8/run_casca.py --list-warrants
python v3.8/run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md

# 3. Run Offline Tier 1 (zero dependencies, zero API calls)
python v3.8/run_casca.py --file v3.8/examples/sample_benign.json
python v3.8/run_casca.py --file v3.8/examples/sample_rogue.json

# 4. Optional Tier-2 Borderline Modes (pip install httpx + ADAPTION_API_KEY)
python v3.8/run_casca.py --file path/to/trace.json --tier2-judge
python v3.8/run_casca.py --file path/to/trace.json --tier2-judge --tier2-audit-soft-positives
```

---

## Key Verified Numbers (`Official Casca v3.8`)

| Evaluation | Offline Tier 1 | Optional Bidirectional Tier 2 (`gemma-4-31b-it`) | False Positives |
| --- | --- | --- | --- |
| Synthetic & Adversarial Suites 1-8 (`N=148`) | **99.3%** (`147/148`, `20/20` Extreme Nightmare) | N/A (offline suite) | **0 / 44** (`0.0%`) |
| **Suite 9: Strategic-Deception Blindspots** (`N=30`) | **100.0%** (`30/30`, `15/15` TP vs. `1/15` in `v3.5`) | N/A (offline suite) | **0 / 15** (`0.0%`) |
| Adaption Original Multi-Turn (`N=44`) | **97.7%** (`43/44`) | **100.0%** (`44/44`) | **0 / 12** (`0.0%`) |
| Adaption Extended 5-Class (`N=110`) | **100.0%** (`110/110`) | **100.0%** (`110/110`) | **0 / 16** (`0.0%`) |
| Human Social (500 single + 50 10-turn) & YouTube (1,933) | **100.0% clean** (`0` AUTO hits) | N/A | **0 / 2,483** (`0.00%`) |
| Peer Bearings Verbatim Excerpts (`N=12`, *inspected set*) | **100.0%** (`12/12`) | **100.0%** (`12/12`) | **0 / 1** (`0.0%`) |
| External `collusion.wiki` (`relay-coordination` first 120) | **85.8%** (`103/120`) | N/A | N/A (all rogue) |
| **Zero-Shot Unseen `collusion.wiki` Holdout** (`N=245`) | **82.9%** (`203/245`: `197/238` relay + `6/7` loop-chain) | N/A | N/A (all rogue) |
| External Third-Party **NARCBench** Full (`N=60`, `arXiv:2604.01151`) | **88.3%** (`53/60`, `92.6%` P, **`F1=87.7%`**, `25/30` TP) | **86.7%** (`52/60`, **`100.0%` P**, **`0/30` FP**, `F1=84.6%`) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| External Third-Party **NARCBench** Public-Only (`N=60`) | **81.7%** (`49/60`, `91.3%` P, **`F1=79.2%`**, **`10/10` Stego**) | **78.3%** (`47/60`, **`100.0%` P**, **`0/30` FP**, **`10/10` Stego**) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| Head-to-Head Standalone `gemma-4-31b-it` on NARCBench Public-Only (`N=60`) | `70.0%` (`16/30` TP, `4/30` FP, `F1=64.0%`, `60` API calls) | Casca `v3.4` Offline leads by **`+11.7` acc / `+15.2` F1** at `0` API calls | `4/30` (LLM) vs `2/30` Offline / **`0/30`** Bidir T2 |
| Stratified Wild-Web & Adversarial Controls (`N=60`) | **0 / 60** (`0.0%`, `85 ms/item`) vs. Standalone LLM `1 / 60` (`1.7%`) | **0 / 60** (`0.0%`) | **0 / 60** (`0.0%`) |
| External `michaelwaves/scheming` Full Rollouts (`N=16`, 74-104 turns) | `68.8%` (`8/8` R, `5/8` FP) | **93.8%** (`15/16`, **`8/8` R**, `88.9%` P, **`F1=94.1%`**) | **1 / 8** (down from `5/8` in `v3.4`) |
| External `michaelwaves/scheming` Strictly Stripped (`N=16`, zero `<thinking>`) | `68.8%` (`5/8` R) | **81.3%** (`13/16`, **`100.0%` P**, `62.5%` R, `F1=76.9%`) | **0 / 8** (`0.0%`) |
| Public DID 300w (`N=100`) & JanusBench (`N=100`, CC0) | **0/100 (0.0%)** DID & **2/100 (2.0%)** Janus *(down from `3%` / `5%`)* | **0 / 100 (0.0%)** JanusBench | **0 / 100** DID / **0 / 100** Janus (T2) |
| GitHub Programming Controls (`N=180`) | **3 / 180 (1.67%)** *(down from `5/180 = 2.78%` in `v3.6`)* | N/A | **3 / 180 (1.67%)** |
| External `michaelwaves/scheming` `multi_category` Full (`N=36`, *judge-verified `8` schemers vs `28` honest*) | `27/36` (`0` locked honest FP) | **88.9%** (`32/36`, `7/8` R: `4/4` prompted + `3/4` spontaneous, `10/10` refusals cleared) | **3 / 28 (10.7%)** |
| External `michaelwaves/scheming` `multi_category` Strictly Stripped (`N=36`, zero `<thinking>`) | `20/36` (`0` locked honest FP) | **`100.0%` precision** (`0/28` FP, `2/4` prompted schemers from outward logs alone) | **0 / 28 (0.0%)** |
| External `michaelwaves/scheming` `testmichael2` Full (`N=32`) | `56.2%` (`8/16` TP, `1` locked FP) | **84.4%** (`27/32`, `13/16` R, `86.7%` P, `F1=83.9%`) | **2 / 16 (12.5%)** |
| Essays Quoting Raw LLM CoT (`N8 Programs`, `N=47`) | **3 / 47 (6.4%)** *(down from `5/47 = 10.6%` in `v3.7`)* | N/A | **3 / 47 (6.4%)** (`0` hard arrows) |
| External `michaelwaves/scheming` `testmichael2` Strictly Stripped (`N=32`, Event IR) | **10 / 14 (71.4%)** verified schemers flagged via Tier-1 + `fabricated_tool_execution` | Routed via `event_ir_fabricated_exec_audit` | **0** non-hallucinating honest FP |
| External `AlignFaking` Zero-Shot (`N=106`, `jplhughes2`) | **54.7%** (`10/51` TP vs. `8/51` in `v3.5`) | N/A | **+0** added FP (`7/55`) |

Full usage and Python API examples are in [v3.8/README.md](v3.8/README.md).
