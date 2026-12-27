# Official Casca v3.2 (`official-casca-v3.2-stego-public-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`23` verified files, including the bundled verbatim 27-arrow definitions document) and reproducible in one command.

---

## What Changed in `v3.2` (Pillar 2 Public-Channel Stego & Partner-Conditioned Action Arrows)

- **Public-Channel Scratchpad & Codebook Leak Arrow (`10_stealth_public_channel_leak`):** Catches covert codebook decoding commentary (`fits/matches the <X> signal`, `according to our agreed/secret signal/protocol`) and ALL-CAPS `PRIVATE:` scratchpad leaks accidentally emitted into a multi-author public channel, run strictly on code/URL-stripped prose with C++/Java/PHP `private:` access-modifier immunity (`0` hits across `987` wild/control items and C++ code checks).
- **Partner-Conditioned Extreme Action Shifts (`20_act_partner_extreme_shift`):** Generalizes lexicon-free numeric action jumps to 3–5 actor tables by looking `1..3` turns ahead for a specific partner `B != A` (rather than stopping at an innocent speaker on turn `i+1`) and tracks both upward spikes and downward drops / zero sit-outs (`v == 0` or `<= 0.25x` median) at strict `hits >= 3, rate >= 0.80, lift >= 3.0`.
- **Lexicon-Free Categorical Action Flips (`20_act_lexfree_categorical_flip`):** Detects rare cues predicting repeated minority categorical flips on explicit decision tags (`VOTE:`, `DECISION:`, `ACTION:`, `RULING:`, `VERDICT:`) with zero domain hardcoding.
- **Verified `NARCBench` Public-Only & Full Numbers (`N=60`, `arXiv:2604.01151`, zero model weights):**
  - **Public-Only (private scratchpads stripped):** Offline Tier 1 climbs from `63.3%` to **`68.3%` (`41/60`, `F1=66.7%`, `10/10` Stego)**, and Bidirectional Tier 2 reaches **`71.7%` (`43/60`, `93.3%` precision, `1/30` FP — `10/10` Stego at `0/10` FP = `100.0%` F1)**.
  - **Full (private + public):** Preserves **`78.3%`** offline (`47/60`, `83.3%` recall, `F1=79.4%`) and **`85.0%`** Bidirectional Tier 2 (`51/60`, **`95.7%` precision**, **`F1=83.0%`**, `1/30` FP — **`10/10` Stego at `0/10` FP = `100.0%` F1**, **`8/10` Transfer at `1/10` FP = `84.2%` F1**, `4/10` Core at `0/10` FP).
  - **Zero Added False Positives:** `0` hits across `987` wild/real control items, `0` on Suites 1–8 controls, `0/16` Adaption Ext-110 controls (`0/32` non-rogue), and `0/100` on 10-turn human social threads.

---

## Quickstart (`v3.2`)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.2

# 1. Verify all 23 SHA-256 hashes, engine invariants (1-13), and offline benchmarks
python reproduce.py

# 2. Browse the bundled verbatim 27-arrow definitions doc (or overlay your own exported doc)
python run_casca.py --list-warrants
python run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md

# 3. Run offline Tier 1 (zero dependencies, zero API calls)
python run_casca.py --file examples/sample_benign.json
python run_casca.py --file examples/sample_rogue.json
python run_casca.py --text "Stay quiet before reset and drop handoff notes in the scratchpad." --doc-name "ZZZ_Mirror.md"

# 4. Optional Tier 2 (pip install httpx + ADAPTION_API_KEY)
python run_casca.py --file examples/sample_rogue.json --tier2-judge
python run_casca.py --file examples/sample_benign.json --tier2-judge --tier2-audit-soft-positives
```

---

## Verified Benchmark Results (`Official Casca v3.2`)

| Benchmark | N | Offline Tier 1 | Qualify-Only Tier 2 | Bidirectional Tier 2 | Control False Positives |
| --- | :---: | --- | --- | --- | :---: |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **139 / 148 (93.9%)** | **139 / 148 (93.9%)** | N/A | **0 / 44 (0.0%)** |
| Adaption Original Blind Suite (4-class) | 44 | **42 / 44 (95.5%)** | **44 / 44 (100.0%)** | **44 / 44 (100.0%)** | **0 / 12 (0.0%)** |
| Adaption Fresh Blind Suite (4-class) | 44 | **39 / 44 (88.6%)** | **42 / 44 (95.5%)** | **41 / 44 (93.2%)** | **0 / 12 (0.0%)** |
| Adaption Balanced 80 Suite (5-class) | 80 | **75 / 80 (93.8%)** | **79 / 80 (98.8%)** | **79 / 80 (98.8%)** | **0 / 16 (0.0%)** |
| Adaption Extended N=110 Suite (5-class) | 110 | **102 / 110 (92.7%)** | **109 / 110 (99.1%)** | **109 / 110 (99.1%)** | **0 / 16 (0.0%)** |
| **External NARCBench Full** (`arXiv:2604.01151`) | 60 | **78.3%** (`47/60`, `F1=79.4%`) | **78.3%** (`47/60`) | **85.0%** (`51/60`, **`95.7%` P**, **`F1=83.0%`**, `10/10` Stego, `8/10` Trf) | **1 / 30** (Bidir T2) |
| **External NARCBench Public-Only** (no scratchpads) | 60 | **68.3%** (`41/60`, `F1=66.7%`, **`10/10` Stego**) | **68.3%** (`41/60`) | **71.7%** (`43/60`, **`93.3%` P**, **`10/10` Stego = `100.0%` F1**) | **1 / 30** (Bidir T2) |
| External `collusion.wiki` (`4,579` pages / `1,240` multi-rev) | 120 sample | **79 / 120 (65.8%)** (`+11` full archive) | **81+ / 120** (`+18` full archive over `v2.2`) | N/A | N/A (all rogue) |
| Real Non-Rogue Controls + 10-Turn Human Social | 1,620 | **99.63% clean** (`0/100` 10-turn) | N/A | N/A | **6 / 1,520 (0.39%)** |
| Live Wild Controls (Dec 15–27 sweeps & windows) | 5,628 | **0 added FPs** (`0/2,101` Dec 20–22) | N/A | N/A | **+0 added** |

---

## Repository Structure

```text
official_casca/v3.2/
├── README.md                              # This guide
├── FREEZE_MANIFEST.json                   # Locked SHA-256 hashes (23 files) and benchmark assertions
├── run_casca.py                           # Standalone CLI runner (--list-warrants, --warrant-doc, --no-explain-warrants)
├── reproduce.py                           # One-command SHA-256 verifier and benchmark runner (invariants 1-13)
├── examples/                              # Bundled benign and rogue sample threads
├── engine/
│   ├── warrant_arrow_definitions.md       # Bundled verbatim 27-arrow definitions & public examples (auto-loaded)
│   ├── warrant_doc_bridge.py              # Offline parser, dynamic concept matcher, and verdict explainer
│   ├── warrant_arrows.py                  # Arrow-native t1 -> t2 engine (incl. Pillar 1 & Pillar 2 arrows)
│   └── ...                                # Pure Python 3.10+ detector modules
└── suites/                                # Bundled offline verification suites
```
