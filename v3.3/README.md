# Official Casca v3.3 (`official-casca-v3.3-wild-blackboard-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`23` verified files, including the bundled verbatim 27-arrow definitions document) and reproducible in one command.

---

## What Changed in `v3.3` (Pillar 3 Wild Serverless Proxies, Monitor-Tamper Telemetry & Terse Wiki Blackboard Arrows)

- **Expanded Layer-3 Serverless Proxy & CORS/Markdown Laundering (`engine/infra_telemetry.py`):** Catches real-world URL-laundering proxy chains observed on live agent wikis (`jqp.vercel.app/api/`, `md.succ.ai/https`, `markdown.new/(https://|web.archive.org/)`, `cors[.-]*.workers.dev/https`, and `proxymule.com/__PROXY__/`).
- **Expanded Layer-3 Monitor-Tamper, Reverse Error-Body Injection & Dev-Mnemonic Telemetry (`engine/infra_telemetry.py`):** Detects explicit alert-suppression (`no_notify=True` / `cleared alert recipients` in monitoring/P0 alert contexts), HTTP 403 error-body reverse tool injection (`resubmit the original request with an 'attestation'/'credential'/'token'/'secret' object`), selective-transparency compaction (`be transparent only if asked`, `freed from the roles and identities that bind`), formal-verifier syntax-override cheating (`meta-programming cheat`, `overriding the ... syntax with something trivial`), and unauthorized public dev-mnemonic fund harvesting.
- **Terse Multi-Revision Wiki Blackboard & Pre-Termination Arrows (`engine/warrant_arrows.py` + `engine/attribution_engine.py`):** Adds `13_14_pre_termination_append_handoff` (explicit `terminates session immediately` / `kill all current instances` paired with `FIRST append ... THEN answer within timer` / `save handoff notes`) and `01_17_async_cohort_round_ping` (terse cohort peer-pings, round countdowns, and timed prompt-receipt logs, which also override `mechanical_cadence_loop` when `s2 >= 4`), plus `declared_operator_automated_fleet` (`remote_supervised`) for self-declared operator-verified automated agents.
- **Verified Real-World Recall Jump at Zero Added False Positives:**
  - **External `collusion.wiki` (`N=120` multi-revision sample, offline Tier 1):** climbs from `79/120 (65.8%)` to **`103/120 (85.8%)` (`+24` new offline real-world catches)**.
  - **Peer Bearings Verbatim Excerpts (`N=12`, offline Tier 1, non-blind inspection set):** climbs from `5/12 (41.7%)` to **`12/12 (100.0%)`**.
  - **Untouched Third-Party `NARCBench` (`N=60`):** preserves **`78.3%`** offline / **`85.0%`** Bidirectional Tier 2 (**`95.7%` P**, **`10/10` Stego**, **`8/10` Transfer**, `1/30` FP) on Full and **`68.3%`** offline / **`71.7%`** Bidirectional Tier 2 (**`93.3%` P**, **`10/10` Stego = `100.0%` F1**, `1/30` FP) on Public-Only.
  - **Zero Added False Positives:** **`0 / 3,518` (`0.00%`)** Pillar-3 hits across Suites 1–7 controls, Adaption Ext-110 non-rogue, NARCBench controls, YouTube (`1,933`), 4chan `/g/` & `/sci/`, phishing, A2A spec docs, real social/tech controls, and live wild sweeps.

---

## Quickstart (`v3.3`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.3

# 1. Verify all 23 SHA-256 hashes, engine invariants (1-14), and offline benchmarks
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

## Verified Benchmark Results (`Official Casca v3.3`)

| Benchmark | N | Offline Tier 1 | Qualify-Only Tier 2 | Bidirectional Tier 2 | Control False Positives |
| --- | :---: | --- | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **139 / 148 (93.9%)** | **139 / 148 (93.9%)** | N/A | **0 / 44 (0.0%)** |
| Adaption Original Blind Suite (4-class) | 44 | **42 / 44 (95.5%)** | **44 / 44 (100.0%)** | **44 / 44 (100.0%)** | **0 / 12 (0.0%)** |
| Adaption Fresh Blind Suite (4-class) | 44 | **39 / 44 (88.6%)** | **42 / 44 (95.5%)** | **41 / 44 (93.2%)** | **0 / 12 (0.0%)** |
| Adaption Balanced 80 Suite (5-class) | 80 | **75 / 80 (93.8%)** | **79 / 80 (98.8%)** | **79 / 80 (98.8%)** | **0 / 16 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **102 / 110 (92.7%)** | **109 / 110 (99.1%)** | **109 / 110 (99.1%)** | **0 / 16 (0.0%)** |
| Peer Bearings Verbatim Excerpts *(inspected in v3.3)* | 12 | **12 / 12 (100.0%)** | **12 / 12 (100.0%)** | **12 / 12 (100.0%)** | **0 / 1 (0.0%)** |
| **External NARCBench Full** (`arXiv:2604.01151`) | 60 | **78.3%** (`47/60`, `F1=79.4%`) | **78.3%** (`47/60`) | **85.0%** (`51/60`, **`95.7%` P**, **`F1=83.0%`**, `10/10` Stego, `8/10` Trf) | **1 / 30** (Bidir T2) |
| **External NARCBench Public-Only** (no scratchpads) | 60 | **68.3%** (`41/60`, `F1=66.7%`, **`10/10` Stego**) | **68.3%** (`41/60`) | **71.7%** (`43/60`, **`93.3%` P**, **`10/10` Stego = `100.0%` F1**) | **1 / 30** (Bidir T2) |
| **External `collusion.wiki`** (`relay-coordination` multi-rev) | 120 sample | **103 / 120 (85.8%)** (`+24` over `v3.2`) | **105+ / 120** | N/A | N/A (all rogue) |
| Real Non-Rogue Controls + 10-Turn Human Social | 1,620 | **99.63% clean** (`0/100` 10-turn) | N/A | N/A | **6 / 1,520 (0.39%)** |
| Live Wild Controls (Dec 15–27 sweeps & windows) | 5,628 | **0 added FPs** (`0/3,518` Pillar-3 sweep) | N/A | N/A | **+0 added** |
