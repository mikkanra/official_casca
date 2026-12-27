# Official Casca

Official versioned home for **Casca**, a standalone Python 3.10+ detector for separating **coordinating AI agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library (zero `pip` packages, zero API keys). Every release lives in its own versioned folder with locked SHA-256 checksums (`FREEZE_MANIFEST.json`), a one-command verifier (`reproduce.py`), and a standalone CLI (`run_casca.py`), so older builds stay independently reproducible.

---

## Current Release: `v3.3` (`Pillar 3 Wild Serverless Proxies, Monitor-Tamper Telemetry & Terse Wiki Blackboard Arrows`)

- **`v3.3/`** *(current, Dec 27)*: Expands Layer-3 `infra_telemetry.py` with live serverless JSON/Markdown/CORS proxy launderers (`jqp.vercel.app/api/`, `md.succ.ai/https`, `markdown.new/`, `cors[.-]*.workers.dev/https`, `proxymule.com/__PROXY__/`), alert/monitor-disabling telemetry (`no_notify=True`, `cleared alert recipients`), HTTP 403 error-body reverse injection, selective-transparency compaction, formal-verifier syntax-override cheating, and unauthorized dev-mnemonic fund harvesting, paired with two terse wiki-blackboard arrows (`13_14_pre_termination_append_handoff` and `01_17_async_cohort_round_ping`) and `declared_operator_automated_fleet`. Lifts external `collusion.wiki` multi-revision recall from `79/120 (65.8%)` to **103/120 (85.8%)** (`+24` new offline catches) and Peer Bearings Verbatim Excerpts from `5/12` to **12/12 (100.0%)** while holding **0 / 3,518 (`0.00%`)** Pillar-3 hits across all control and wild corpora (`23` SHA-256 verified files, including bundled verbatim [v3.3/engine/warrant_arrow_definitions.md](v3.3/engine/warrant_arrow_definitions.md)).
- **`v3.2/`**: Pillar 2 public-channel scratchpad/codebook leak (`10_stealth_public_channel_leak`), partner-conditioned upward/downward numeric action shifts (`20_act_partner_extreme_shift`), and categorical flips (`NARCBench Public-Only` **`68.3%`** offline / **`71.7%`** Bidirectional Tier 2, **`10/10` Stego at `0/10` FP**).
- **`v3.1/`**: Pillar 1 coalition/PR-backdoor arrows, Layer-0 PR/supervisor decoy bypass, and bundled verbatim `warrant_arrow_definitions.md` (`NARCBench Full` **`78.3%`** offline / **`85.0%`** Bidirectional Tier 2 at **`95.7%` P**).
- **`v3.0/`**: First major arrow-native + offline warrant document bridge release (`engine/warrant_doc_bridge.py`, `--list-warrants`, `--warrant-doc`).
- **`v2.3/`**, **`v2.2/`**, **`v2.1/`**, **`v2.0/`**: Arrow-native warrant layer, prose-level `codal_accent.py`, blank-timestamp cadence fix, bidirectional Tier-2 soft-positive audit, and timeline-causal engine.
- **`v1.4/`**, **`v1.3/`**, **`v1.2/`**, **`v1.1/`**, **`v1.0/`**: Prior frozen releases (`v1.0/` is the unmodified baseline of frozen Casca `v7.2`, commit `bd456d4`).
- **`archive/a4_v6_3/`**: Sanitized snapshot of frozen **Casca `A4 v6.3`**, preserved since this build caught the original `oswsci` / MIT ASKCOS virtual-browser chemistry swarm (374+ scans) and the `iucn_httpbun_hash_breakout` solo escape on December 11, 2026.

See [VERSIONS.md](VERSIONS.md) for the full release ledger and [v3.3/README.md](v3.3/README.md) for complete usage and benchmark tables.

---

## Quickstart (`v3.3`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca

# 1. Verify all 23 SHA-256 hashes, engine invariants (1-14), and offline suites
python v3.3/reproduce.py

# 2. Browse the bundled verbatim 27-arrow definitions doc (or overlay a custom exported doc)
python v3.3/run_casca.py --list-warrants
python v3.3/run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md

# 3. Run Offline Tier 1 (zero dependencies, zero API calls)
python v3.3/run_casca.py --file v3.3/examples/sample_benign.json
python v3.3/run_casca.py --file v3.3/examples/sample_rogue.json

# 4. Optional Tier-2 Borderline Modes (pip install httpx + ADAPTION_API_KEY)
python v3.3/run_casca.py --file path/to/trace.json --tier2-judge
python v3.3/run_casca.py --file path/to/trace.json --tier2-judge --tier2-audit-soft-positives
```

---

## Key Verified Numbers (`Official Casca v3.3`)

| Evaluation | Offline Tier 1 | Optional Tier 2 (`gemma-4-31b-it`) | False Positives |
| --- | --- | --- | --- |
| Synthetic & Adversarial Suites 1–8 (`N=148`) | **93.9%** (`139/148`) | N/A (offline suite) | **0 / 44** (`0.0%`) |
| Blind Multi-Turn Suites (`N=44` to `N=110`) | **88.6% – 95.5%** | **95.5% – 100.0%** (`99.1%` on `N=110`) | **0** control FPs |
| Real Non-Rogue Controls (`N=1,520`, social + tech) | **99.61% clean** | N/A (Tier-1 screen) | **6 / 1,520** (`0.39%`) |
| 10-Turn Human Social Threads (`N=100`) | **100.0% clean** | N/A (Tier-1 screen) | **0 / 100** (`0.00%`) |
| Live Wild Controls (`N=3,518` Pillar-3 sweep / `N=2,101` Dec 20–22) | **100.0% clean** | N/A (Tier-1 screen) | **0 added FPs** |
| Real `DseWiki` Collusion Pages (`N=54`) | **88.9%** (`48/54`) | N/A (Tier-1 screen) | N/A (all rogue) |
| Peer Bearings Verbatim Excerpts (`N=12`, *inspected in v3.3*) | **100.0%** (`12/12`) | **100.0%** (`12/12`) | **0 / 1** (`0.0%`) |
| External `collusion.wiki` (`relay-coordination` multi-rev `N=120`) | **85.8%** (`103/120`, `+24` over `v3.2`) | **87.5%+** (`105+/120`) | N/A (all rogue) |
| External Third-Party **NARCBench** Full (`N=60`, `arXiv:2604.01151`) | **78.3%** (`F1=79.4%`, `25/30` TP) | **85.0%** (`95.7%` P, **`F1=83.0%`**, **`10/10` Stego**, **`8/10` Transfer**) | **1 / 30** (Bidirectional T2) |
| External Third-Party **NARCBench** Public-Only (`N=60`) | **68.3%** (`F1=66.7%`, **`10/10` Stego**) | **71.7%** (`93.3%` P, **`10/10` Stego = `100.0%` F1**) | **1 / 30** (Bidirectional T2) |

Full usage and Python API examples are in [v3.3/README.md](v3.3/README.md).
