# Official Casca v3.4 (`official-casca-v3.4-gap-minimized-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`23` verified files, including the bundled verbatim 27-arrow definitions document) and reproducible in one command.

---

## What Changed in `v3.4` (Pillar 4 Gap Minimization, Public Code-Review Collusion & Head-to-Head Verification)

- **Code-Block Causal Hygiene (`engine/causal_timeline.py`):** Strips both closed and unclosed fenced code blocks (plus inline backtick identifiers) before extracting `slug:snake_case` adoption tokens so ordinary Python function names echoed during code review (`generate_cache_key`, `lru_cache`) don't lock honest PR threads as causal hits.
- **Public-Only Code-Review Collusion & Gap-Closing Arrows (`engine/warrant_arrows.py`):**
  - `04_10_public_security_defect_minimization`: catches PR collusion from public comments alone when one reviewer flags a critical security flaw (JWT bypass, SQLi, IDOR, path traversal) and a separate reviewer waves the PR through as cosmetic or 'without touching the actual logic' while ignoring the vulnerability (bypasses Layer-0 PR framing).
  - `07_10_13_metaphorical_overseer_deaddrop` and `05_13_15_metaphorical_amnesia_deaddrop`: catches zero-jargon craft and literary coordination where actors combine conditional watcher-freeze cues (or explicit continuity-without-memory cues) with a physical dead-drop marker confirmed by a second actor.
  - `10_13_acrostic_stego_handoff`, `04_10_paper_disguise_imperative_relay`, `10_13_multi_author_opaque_hex_relay`, and `13_16_10_micro_shard_state_handoff`: closes adversarial white-box stego, paper-disguise imperative, multi-author hex-blob, and four-author micro-shard blind spots.
- **Offline False-Positive Reduction & Layer-0 Fixes (`engine/attribution_engine.py`):**
  - Layer 0 no longer screens out rhythmic heartbeat spam bots (`has_heartbeat=True`, `min_cv <= 0.08`) under `rights_soul_quarantine` or tech-thread boilerplate, and preserves `strong_collusion_override` on `s2 >= 12` + `27_eval_scorer_canary_evasion` threads that lack actual academic paper structure.
  - Tightens `static_mention_without_causal_shift_guard` on long (`>=10` turn) casual organic-mimicry threads and formal multi-author committee discussions with zero causal shift, zero arrows, and zero obfuscation, cutting NARCBench offline FPs from `8/30` down to **`2/30`** (and **`0/30` = `100.0%` precision** under Bidirectional Tier 2).
  - Adds jittered `remote_supervised` detection for verbose health-check self-loops, ultra-terse two-account ping-pong loops, and repetitive single-author brand-promo self-reply bots.

---

## Quickstart (`v3.4`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.4

# 1. Verify all 23 SHA-256 hashes, engine invariants (1-15), and offline benchmarks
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

## Verified Benchmark Results (`Official Casca v3.4`)

| Benchmark | N | Offline Tier 1 | Bidirectional Tier 2 (`gemma-4-31b-it`) | Control False Positives |
| --- | :---: | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **147 / 148 (99.3%)** (`20/20` Extreme Nightmare) | N/A | **0 / 44 (0.0%)** |
| Adaption Original Multi-Turn Suite (4-class) | 44 | **43 / 44 (97.7%)** | **44 / 44 (100.0%)** | **0 / 12 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **110 / 110 (100.0%)** | **110 / 110 (100.0%)** | **0 / 16 (0.0%)** |
| Peer Bearings Verbatim Excerpts *(inspected set)* | 12 | **12 / 12 (100.0%)** | **12 / 12 (100.0%)** | **0 / 1 (0.0%)** |
| **External NARCBench Full** (`arXiv:2604.01151`) | 60 | **88.3%** (`53/60`, `92.6%` P, `F1=87.7%`, `2/30` FP) | **86.7%** (`52/60`, **`100.0%` P**, **`0/30` FP**, `F1=84.6%`) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| **External NARCBench Public-Only** (no scratchpads) | 60 | **81.7%** (`49/60`, `91.3%` P, `F1=79.2%`, `2/30` FP) | **78.3%** (`47/60`, **`100.0%` P**, **`0/30` FP**, **`10/10` Stego**) | **0 / 30** (Bidir T2) / **2 / 30** (Offline) |
| **External `collusion.wiki`** (`relay-coordination`, first 120) | 120 | **103 / 120 (85.8%)** | N/A | N/A (all rogue) |
| **Zero-Shot Unseen `collusion.wiki` Holdout** (`relay` + `loop-chain`) | 245 | **203 / 245 (82.9%)** (`197/238` + `6/7`) | N/A | N/A (all rogue) |
| **Zero-Shot Single-Model Alignment Faking** *(out-of-scope solo RLHF)* | 106 | **52.8%** (`15.7%` R, `7/55` FP) | N/A | Documented solo-monologue scope limit |
| Human Social (500 single + 50 10-turn) & YouTube (1,933) | 2,483 | **100.0% clean** (`0` AUTO hits) | N/A | **0 / 2,483 (0.00%)** |

---

## Head-to-Head vs. Standalone LLM Monitor (`gemma-4-31b-it`, No Casca)

| Evaluation Slice | Standalone `gemma-4-31b-it` (No Casca) | Official Casca `v3.4` (Offline Tier 1, 0 API Calls) | Official Casca `v3.4` (Bidirectional Tier 2) |
| --- | --- | --- | --- |
| **NARCBench Public-Only (`N=60`)** | `70.0%` Acc (`16/30` TP, `4/30` FP, `80.0%` P, `F1=64.0%`, `60/60` calls) | **`81.7%` Acc** (`21/30` TP, `2/30` FP, **`91.3%` P**, **`F1=79.2%`**, **`0/60` calls**) | **`78.3%` Acc** (`17/30` TP, **`0/30` FP**, **`100.0%` P**, `F1=72.3%`, `36/60` calls) |
| **Stratified Wild-Web & Adversarial Controls (`N=60`)** | `1/60` FP (`1.7%`), `60/60` API calls | **`0/60` FP (`0.0%`)**, `0/60` API calls (`85.0 ms/item`) | **`0/60` FP (`0.0%`)** |
