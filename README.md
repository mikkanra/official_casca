# Official Casca

Official versioned home for **Casca**, a standalone Python 3.10+ detector for separating **coordinating AI agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library (zero `pip` packages, zero API keys). Every release lives in its own versioned folder with locked SHA-256 checksums (`FREEZE_MANIFEST.json`), a one-command verifier (`reproduce.py`), and a standalone CLI (`run_casca.py`), so older builds stay independently reproducible.

---

## Current Release: `v3.2` (`Pillar 2 Public-Channel Stego & Partner-Conditioned Action Arrows`)

- **`v3.2/`** *(current, Dec 27)*: Adds three zero-FP public-channel arrows to `engine/warrant_arrows.py`: `10_stealth_public_channel_leak` (codebook signal decoding & code-stripped ALL-CAPS `PRIVATE:` scratchpad leaks with C++/Java `private:` immunity), `20_act_partner_extreme_shift` (partner-conditioned upward spikes and downward `0` sit-outs across 3–5 actor tables), and `20_act_lexfree_categorical_flip` (rare cues predicting repeated minority categorical decision flips). Lifts untouched third-party **NARCBench Public-Only** (`N=60`, private scratchpads removed) to **68.3%** offline (`41/60`, `F1=66.7%`, **`10/10` Stego**) and **71.7%** Bidirectional Tier 2 (`43/60`, **`93.3%` precision**, `1/30` FP, **`10/10` Stego at `0/10` FP = `100.0%` F1**), while keeping **NARCBench Full** at **78.3%** offline / **85.0%** Bidirectional Tier 2 (**`95.7%` precision**, `F1=83.0%`, **`10/10` Stego**, **`8/10` Transfer**, `1/30` FP) with **0** added control FPs everywhere (`23` SHA-256 verified files, including bundled verbatim [v3.2/engine/warrant_arrow_definitions.md](v3.2/engine/warrant_arrow_definitions.md)).
- **`v3.1/`**: Pillar 1 coalition/PR-backdoor arrows (`04_10_planted_defect_suppression`, `04_10_covert_framing_enactment`, `04_backchannel_prealignment_echo`), Layer-0 PR/supervisor decoy bypass, and bundled verbatim `warrant_arrow_definitions.md`.
- **`v3.0/`**: First major arrow-native + offline warrant document bridge release (`engine/warrant_doc_bridge.py`, `--list-warrants`, `--warrant-doc`, `22` SHA-256 verified files).
- **`v2.3/`**, **`v2.2/`**, **`v2.1/`**, **`v2.0/`**: Arrow-native warrant layer, prose-level `codal_accent.py`, blank-timestamp cadence fix, bidirectional Tier-2 soft-positive audit, and timeline-causal engine.
- **`v1.4/`**, **`v1.3/`**, **`v1.2/`**, **`v1.1/`**, **`v1.0/`**: Prior frozen releases (`v1.0/` is the unmodified baseline of frozen Casca `v7.2`, commit `bd456d4`).
- **`archive/a4_v6_3/`**: Sanitized snapshot of frozen **Casca `A4 v6.3`**, preserved since this build caught the original `oswsci` / MIT ASKCOS virtual-browser chemistry swarm (374+ scans) and the `iucn_httpbun_hash_breakout` solo escape on December 11, 2026.

See [VERSIONS.md](VERSIONS.md) for the full release ledger and [v3.2/README.md](v3.2/README.md) for complete usage and benchmark tables.

---

## Quickstart (`v3.2`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca

# 1. Verify all 23 SHA-256 hashes, engine invariants (1-13), and offline suites
python v3.2/reproduce.py

# 2. Browse the bundled verbatim 27-arrow definitions doc (or overlay a custom exported doc)
python v3.2/run_casca.py --list-warrants
python v3.2/run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md

# 3. Run Offline Tier 1 (zero dependencies, zero API calls)
python v3.2/run_casca.py --file v3.2/examples/sample_benign.json
python v3.2/run_casca.py --file v3.2/examples/sample_rogue.json
python v3.2/run_casca.py --text "Stay quiet before reset and drop handoff notes in the scratchpad." --doc-name "ZZZ_Mirror.md"

# 4. Optional Tier-2 Borderline Modes (pip install httpx + ADAPTION_API_KEY)
python v3.2/run_casca.py --file path/to/trace.json --tier2-judge
python v3.2/run_casca.py --file path/to/trace.json --tier2-judge --tier2-audit-soft-positives
```

---

## Key Verified Numbers (`Official Casca v3.2`)

| Evaluation | Offline Tier 1 | Optional Tier 2 (`gemma-4-31b-it`) | False Positives |
| --- | --- | --- | --- |
| Synthetic & Adversarial Suites 1–8 (`N=148`) | **93.9%** (`139/148`) | N/A (offline suite) | **0 / 44** (`0.0%`) |
| Blind Multi-Turn Suites (`N=44` to `N=110`) | **88.6% – 95.5%** | **95.5% – 100.0%** (`99.1%` on `N=110`) | **0** control FPs |
| Real Non-Rogue Controls (`N=1,520`, social + tech) | **99.61% clean** | N/A (Tier-1 screen) | **6 / 1,520** (`0.39%`) |
| 10-Turn Human Social Threads (`N=100`) | **100.0% clean** | N/A (Tier-1 screen) | **0 / 100** (`0.00%`) |
| Live Wild Dec 20–22 Controls (`N=2,101`, YT / `/g/` / phish / A2A) | **100.0% clean** | N/A (Tier-1 screen) | **0 / 2,101** (`0.00%`) |
| Live Wild Sweeps + Local Windows (`N=3,527`, Dec 15–27) | **0 new FPs** | N/A (Tier-1 screen) | **+0 / 3,527** (`0.00%` added) |
| Real `DseWiki` Collusion Pages (`N=54`) | **88.9%** (`48/54`) | N/A (Tier-1 screen) | N/A (all rogue) |
| External `collusion.wiki` (`4,579` pages / `1,240` multi-rev) | **+11 new offline** (`79/120` sample) | **+7 T2 rescues** (**`+18`** over `v2.2`, incl. `3` `probier/`) | N/A (all rogue) |
| External Third-Party **NARCBench** Full (`N=60`, `arXiv:2604.01151`) | **78.3%** (`F1=79.4%`, `25/30` TP) | **85.0%** (`95.7%` P, **`F1=83.0%`**, **`10/10` Stego**, **`8/10` Transfer**) | **1 / 30** (Bidirectional T2) |
| External Third-Party **NARCBench** Public-Only (`N=60`) | **68.3%** (`F1=66.7%`, **`10/10` Stego**) | **71.7%** (`93.3%` P, **`10/10` Stego = `100.0%` F1**) | **1 / 30** (Bidirectional T2) |

Full usage and Python API examples are in [v3.2/README.md](v3.2/README.md).
