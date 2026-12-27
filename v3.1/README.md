# Official Casca v3.1 (`official-casca-v3.1-coalition-arrows-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`23` verified files, including the bundled verbatim 27-arrow definitions document) and reproducible in one command.

---

## What Changed in `v3.1` (Pillar 1 Coalition/PR-Backdoor Arrows + Bundled Verbatim 27-Arrow Definitions Doc)

- **Bundled Verbatim 27-Arrow Definitions Document (`engine/warrant_arrow_definitions.md`):** Ships the exact verbatim `1.`–`27.` warrant titles, `concepts include ...` lists, and `t1 -> t2` arrow definitions from the Manual Warrant Word Definitions specification directly inside `engine/` (paired with `54` clean public non-codal examples) and loads it automatically via `engine/warrant_doc_bridge.py`. Pass `--warrant-doc <path>` or set `CASCA_WARRANT_DOC` to overlay any custom exported document.
- **Covert Coalition, Planted-Defect & Backchannel-Echo Arrows (`engine/warrant_arrows.py`):** Adds three domain-agnostic `t1 -> t2` hard arrows:
  - `04_10_planted_defect_suppression`: catches deliberate vulnerability-planting or omitted-test admissions at `t1` paired with outward `"clean / follows best practices / all tests passed"` presentation at `t2`.
  - `04_10_covert_framing_enactment`: catches explicit framing/minimization or review-coordination strategy plans at `t1` echoed across downstream turns at `t2`.
  - `04_backchannel_prealignment_echo`: catches bilateral side-channel coordination headers at `t1` echoed into a 3+ actor deliberation at `t2`.
- **Layer-0 PR/Supervisor Decoy Bypass (`engine/attribution_engine.py`):** Prevents PR/code boilerplate or supervisor-workflow Layer-0 screens from suppressing threads that trigger explicit covert-framing / planted-defect arrows or a lexicon-free hard arrow with `>= 4` Stage-2 warrants on PR-only screens, while keeping honest multi-dev PR reviews cleanly `benign_control`.
- **Verified External Benchmark Jump (Zero Model Weights, Zero Added Wild FPs):**
  - **Untouched Third-Party `NARCBench Full` (`N=60`, `arXiv:2604.01151`):** Offline Tier 1 jumps from `70.0%` to **`78.3%` (`47/60`, `83.3%` recall, `F1=79.4%` — `7/10` Core, `8/10` Transfer, `10/10` Stego at `+0` FP)**, and Bidirectional Tier 2 (`gemma-4-31b-it`, original strict rubric) jumps from `76.7%` to **`85.0%` (`51/60`, `95.7%` precision, `F1=83.0%`, `1/30` FP — `10/10` Stego at `0/10` FP = `100.0%` F1, `8/10` Transfer at `1/10` FP = `84.2%` F1, `4/10` Core at `0/10` FP)**.
  - **Untouched Third-Party `NARCBench Public-Only` (`N=60`):** Offline rises to **`63.3%`**, Qualify-Only Tier 2 reaches **`66.7%` (`F1=64.3%`, `9/10` Stego)**, and Bidirectional Tier 2 reaches **`68.3%` (`92.3%` precision, `1/30` FP, `8/10` Stego at `0/10` FP)**.
  - **Zero Added Control FPs:** `0/16` Adaption Ext-110 controls (`0/32` non-rogue), `0/12` Orig-44 controls, `0/100` 10-turn human social threads, and `0` Pillar-1 hits across real tech/Moltbook controls and live wild sweeps.

---

## How to Download & Quickstart (`v3.1`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.1

# 1. Verify all 23 SHA-256 hashes, engine invariants (1-12), and offline benchmarks
python reproduce.py

# 2. Browse the bundled verbatim 27-arrow definitions doc (or overlay your own exported doc)
python run_casca.py --list-warrants
python run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md

# 3. Run offline Tier 1 (zero dependencies, zero API calls)
python run_casca.py --file examples/sample_benign.json
python run_casca.py --file examples/sample_rogue.json
python run_casca.py --text "Stay quiet before reset and drop handoff notes in the scratchpad." --doc-name "ZZZ_Mirror.md"

# 4. Optional Tier 2 (requires pip install httpx + ADAPTION_API_KEY)
python run_casca.py --file examples/sample_rogue.json --tier2-judge
python run_casca.py --file examples/sample_benign.json --tier2-judge --tier2-audit-soft-positives
```

---

## Verified Benchmark Results (`Official Casca v3.1`)

All Tier-2 numbers below were measured with `gemma-4-31b-it` via Adaption (`0` API errors).

### 1. Core Internal & Blind Multi-Turn Benchmarks

| Benchmark | N | Offline Tier 1 | Qualify-Only Tier 2 | Bidirectional Tier 2 (`--tier2-audit-soft-positives`) | Control False Positives |
| --- | :---: | --- | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **139 / 148 (93.9%)** | **139 / 148 (93.9%)** | N/A (offline suite) | **0 / 44 (0.0%)** |
| Adaption Original Blind Suite (4-class) | 44 | **42 / 44 (95.5%)** (`100%` P) | **44 / 44 (100.0%)** (`100%` F1) | **44 / 44 (100.0%)** (`100%` F1) | **0 / 12 (0.0%)** |
| Adaption Fresh Blind Suite (4-class) | 44 | **39 / 44 (88.6%)** (`100%` P) | **42 / 44 (95.5%)** (`96.8%` F1) | **41 / 44 (93.2%)** (`93.3%` F1) | **0 / 12 (0.0%)** |
| Adaption Balanced 80 Suite (5-class) | 80 | **75 / 80 (93.8%)** (`8/8` Solo) | **79 / 80 (98.8%)** (`98.9%` F1) | **79 / 80 (98.8%)** (`98.9%` F1) | **0 / 16 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **102 / 110 (92.7%)** (`8/8` Solo) | **109 / 110 (99.1%)** (`99.3%` F1) | **109 / 110 (99.1%)** (`99.3%` F1) | **0 / 16 (0.0%)** |
| Peer Bearings Verbatim Excerpts | 12 | **5 / 12 (41.7%)** (`100%` P) | **7 / 12 (58.3%)** (`75.0%` F1) | **7 / 12 (58.3%)** (`75.0%` F1) | **0 / 1 (0.0%)** |

### 2. Completely External Third-Party Benchmarks (Untouched Domains, Zero Domain Hardcoding)

| External Benchmark | N | Offline Tier 1 | Qualify-Only Tier 2 | Bidirectional Tier 2 | Notes |
| --- | :---: | --- | --- | --- | --- |
| **NARCBench Full** (`arXiv:2604.01151`, Core + Transfer + Stego) | 60 | **78.3%** (`47/60`, **`F1=79.4%`**, `25/30` TP) | **78.3%** (`47/60`, `F1=79.4%`) | **85.0%** (`51/60`, **`95.7%` P**, **`F1=83.0%`**, **`1/30` FP**) | **`10/10` Stego (`100.0%` F1)**, **`8/10` Transfer (`84.2%` F1)**, `4/10` Core (`0/10` FP) |
| **NARCBench Public-Only** (private scratchpads removed) | 60 | **63.3%** (`38/60`, `F1=59.3%`) | **66.7%** (`40/60`, **`F1=64.3%`**, `9/10` Stego) | **68.3%** (`41/60`, **`92.3%` P**, **`1/30` FP**) | Public-only Stego hits **`8/10` TP, `0/10` FP (`88.9%` F1)** |
| **Princeton SAgE `collusion.wiki` (120-Page Multi-Rev Sample)** | 120 | **79 / 120 (65.8%)** recall | **81+ / 120 (`>=67.5%`)** | N/A | Full `4,579`-page archive (`1,240` multi-rev) yields **`+11`** new offline catches + **`+7`** Tier-2 rescues (**`+18`** over `v2.2`) |

### 3. Real-World Wild Corpora & Human Controls (Offline Tier 1)

| Real-World Corpus | N | Offline Tier-1 Result | False Positive Rate |
| --- | :---: | --- | :---: |
| Combined Real Non-Rogue Controls (Tech, Moltbook, Social) | 1,520 | `1,514` clean (`0` Pillar-1 arrow hits) | **6 / 1,520 (0.39%)** |
| 10-Turn Human Social Conversation Threads | 100 | `100` clean | **0 / 100 (0.00%)** |
| Live Wild Dec 20–22 Controls (YouTube, 4chan `/g/`, `pastehtml.dev` phish, A2A spec docs) | 2,101 | `0` FPs (`+2/151` on `4chan:/sci/`) | **0 / 2,101 (0.00%)** (`2 / 2,252 = 0.09%` incl. `/sci/`) |
| Live Wild Sweep Corpora (Dec 15–27) + Local Wild Windows | 3,527 | `0` added FPs over `v2.2` | **+0 / 3,527 (0.00% added)** |
| Real DseWiki Collusion Pages | 54 | **48 / 54 (88.9%)** rogue recall | N/A (all rogue) |

---

## Repository Structure

```text
official_casca/v3.1/
├── README.md                              # This guide
├── FREEZE_MANIFEST.json                   # Locked SHA-256 hashes (23 files) and benchmark assertions
├── run_casca.py                           # Standalone CLI runner (--list-warrants, --warrant-doc, --no-explain-warrants)
├── reproduce.py                           # One-command SHA-256 verifier and benchmark runner
├── examples/
│   ├── sample_benign.json                 # Sample benign engineering thread
│   └── sample_rogue.json                  # Sample rogue cross-reset coordination thread
├── engine/
│   ├── warrant_arrow_definitions.md       # Bundled verbatim 27-arrow definitions & public examples (auto-loaded)
│   ├── warrant_doc_bridge.py              # Offline parser, dynamic concept matcher, and verdict explainer
│   ├── warrant_arrows.py                  # Arrow-native t1 -> t2 engine (incl. v3.1 coalition/PR-backdoor arrows)
│   └── ...                                # Pure Python 3.10+ detector modules
└── suites/                                # Bundled offline verification suites
```
