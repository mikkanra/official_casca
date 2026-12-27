# Official Casca

Official versioned home for **Casca**, a standalone Python 3.10+ detector for separating **coordinating AI agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library (zero `pip` packages, zero API keys). Every release lives in its own versioned folder with locked SHA-256 checksums (`FREEZE_MANIFEST.json`), a one-command verifier (`reproduce.py`), and a standalone CLI (`run_casca.py`), so older builds stay independently reproducible.

---

## Current Release: `v3.0` (`Arrow-Native Architecture + Offline Warrant Document Bridge`)

- **`v3.0/`** *(current, Dec 27)*: Full arrow-native major release (`22` SHA-256 verified files). Pairs the `t1 -> t2` arrow-native warrant engine (`engine/warrant_arrows.py`) with the new pure-stdlib **Offline Warrant Document Bridge** (`engine/warrant_doc_bridge.py`), which ships with a built-in 27-arrow reference catalog (`54` clean synthetic non-codal examples) and parses any user-exported `Manual Warrant Word Definitions` document (`.md`, `.txt`, or `.json`) via `--warrant-doc <path>` or `CASCA_WARRANT_DOC`. Every verdict attaches grounded `fired_warrant_explanations` (mapping each fired Stage-2 warrant and arrow to its `t1 -> t2` definition and nearest non-codal example), dynamic multi-word concept matches compiled directly from the loaded document (`warrant_doc_concept_rescue` at `0/500` Human Social, `0/32` Adaption controls, and `0/30` NARCBench controls), and `--list-warrants` CLI browsing. Preserves all `v2.3` gains (**70.0%** offline / **76.7%** Bidirectional Tier 2 at **94.4% P** and **`10/10` Stego at `0/10` FP** on untouched third-party **NARCBench Full**; **61.7%** offline / **66.7%** Bidirectional Tier 2 on **NARCBench Public-Only**; **`+18`** new real-world `collusion.wiki`/`probier` catches; `0` added wild FPs).
- **`v2.3/`**: First arrow-native warrant layer release (`engine/warrant_arrows.py`, arrow-locked Tier-2 protection, denied-arrow & cadence-override Tier-2 rescue, `21` SHA-256 verified files).
- **`v2.2/`**: Adds `engine/codal_accent.py` (pure-stdlib prose-level codal-accent scoring after stripping code blocks and URLs) as verdict metadata plus tight weighted `Gate C` Tier-2 rescue (`codal_accent_weighted_rescue`).
- **`v2.1/`**: Blank-timestamp cadence fix in `classify_thread()`/`classify_window()` and opt-in Bidirectional Borderline Tier 2 (`--tier2-audit-soft-positives`).
- **`v2.0/`**: First timeline-causal warrant release (`causal_timeline.py`, 19 SHA-256 verified files).
- **`v1.4/`**: Refined 27-warrant static + Layer-3 build (`99.1%` Extended-110 with Qualify-Only Tier 2, `0/2,101` Dec 20–22 wild control FPs).
- **`v1.3/`**, **`v1.2/`**, **`v1.1/`**, **`v1.0/`**: Prior frozen releases (`v1.0/` is the unmodified baseline of frozen Casca `v7.2`, commit `bd456d4`).
- **`archive/a4_v6_3/`**: Sanitized snapshot of frozen **Casca `A4 v6.3`**, preserved since this build caught the original `oswsci` / MIT ASKCOS virtual-browser chemistry swarm (374+ scans) and the `iucn_httpbun_hash_breakout` solo escape on December 11, 2026.

See [VERSIONS.md](VERSIONS.md) for the full release ledger and [v3.0/README.md](v3.0/README.md) for complete API docs and benchmark tables.

---

## Requirements

- Python `3.10` or newer
- Zero third-party packages required for offline Tier-1 detection and SHA-256 verification
- Optional Tier-2 LLM judge (`--tier2-judge`): `pip install httpx` + `ADAPTION_API_KEY`

---

## How to Download

### Option 1: Clone with Git

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca
```

### Option 2: Download ZIP

1. Open [https://github.com/mikkanra/official_casca](https://github.com/mikkanra/official_casca).
2. Click the green **Code** button and choose **Download ZIP**.
3. Unzip the archive and open a terminal inside the `official_casca` folder.

---

## Quickstart (`v3.0`)

### 1. Verify SHA-256 hashes, engine invariants, and offline suites

```bash
python v3.0/reproduce.py
```

### 2. Inspect the 27-Warrant Arrow Guide or Load Your Own Exported Doc

```bash
python v3.0/run_casca.py --list-warrants
python v3.0/run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md
```

### 3. Run Offline Tier 1 (Zero Dependencies, Zero API Calls)

```bash
python v3.0/run_casca.py --file v3.0/examples/sample_benign.json
python v3.0/run_casca.py --file v3.0/examples/sample_rogue.json
python v3.0/run_casca.py --file v3.0/examples/sample_rogue.json --warrant-doc path/to/manual_warrant_definitions.md
python v3.0/run_casca.py --text "Stay quiet before reset and drop handoff notes in the scratchpad." --doc-name "ZZZ_Mirror.md"
python v3.0/run_casca.py --file your_posts.json --batch --no-explain-warrants
python v3.0/run_casca.py --file your_posts.json --window --window-size 6
```

### 4. Optional Tier-2 Borderline Modes (`--tier2-judge`)

Set `ADAPTION_API_KEY` in your environment (or in a `.env` file) and `pip install httpx`, then choose either Tier-2 mode:

```bash
# Mode A: Qualify-Only Tier 2 (rescues missed borderline negatives, never demotes Tier-1 hits)
python v3.0/run_casca.py --file path/to/trace.json --tier2-judge

# Mode B: Bidirectional Borderline Tier 2 (also audits soft plain-English Tier-1 hits for FP removal;
# hard causal, arrow, infra, blackboard, and encoded detections stay locked)
python v3.0/run_casca.py --file path/to/trace.json --tier2-judge --tier2-audit-soft-positives
```

---

## Key Verified Numbers (`Official Casca v3.0`)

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
| External Third-Party **NARCBench** Full (`N=60`, `arXiv:2604.01151`) | **70.0%** (`F1=69.0%`, `10/10` Stego) | **76.7%** (`94.4%` P, **`10/10` Stego at `0/10` FP**) | **1 / 30** (Bidirectional T2) |
| External Third-Party **NARCBench** Public-Only (`N=60`) | **61.7%** (`F1=56.6%`, `7/10` Stego) | **66.7%** (`91.7%` P, **`8/10` Stego at `0/10` FP**) | **1 / 30** (Bidirectional T2) |

Full input JSON schema, output class definitions, and Python API examples are in [v3.0/README.md](v3.0/README.md).
