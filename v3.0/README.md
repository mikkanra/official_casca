# Official Casca v3.0 (`official-casca-v3.0-arrows-doc-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` (`22` verified files) and reproducible in one command.

---

## What Changed in `v3.0` (Full Arrow-Native Architecture + Offline Warrant Document Bridge)

- **Offline Warrant Document Bridge (`engine/warrant_doc_bridge.py`):** Integrates a structured 27-warrant arrow definitions and non-codal examples document directly into the offline Tier-1 checker (`9 ms` parse, zero external dependencies).
  - **Built-in 27-arrow reference catalog:** Ships out of the box with all `27` canonical warrant arrow definitions (`t1 -> t2`), concept phrase lists, and `54` clean synthetic non-codal examples (`--list-warrants` prints the active guide offline).
  - **Live exported Google Doc ingestion (`--warrant-doc <path>` or `CASCA_WARRANT_DOC`):** Export any `Manual Warrant Word Definitions` document as `.md`, `.txt`, or `.json` (for example `File -> Download -> Markdown` or `Plain Text` in Google Docs) and point Casca at it offline. Casca parses all `1.`–`27.` definitions, `concepts include ...` lists, and nested `a.`–`d.` non-codal examples automatically with zero code edits.
  - **Per-verdict arrow grounding (`warrant_doc_bridge`):** Every verdict attaches `doc_concept_hits` (fast per-category multi-word concept matchers compiled directly from the loaded document), `top_exemplar_matches`, and `fired_warrant_explanations` (pairing every fired Stage-2 warrant and `warrant_arrows` arrow with its `t1 -> t2` definition and nearest non-codal example from the loaded document). Pass `--no-explain-warrants` for compact batch JSON.
  - **Dynamic Doc-Concept Borderline Rescue (`warrant_doc_concept_rescue`):** When optional Tier 2 (`--tier2-judge`) is enabled, threads matching `>= 2` distinct multi-word concept families from the loaded warrant document (outside Layer-0 and owner-authorized dev-bus screens) route cleanly to Tier 2 (`0 / 500` queues on Human Social controls, `0 / 32` on Adaption Ext-110 controls, and `0 / 30` on NARCBench controls).
- **Arrow-Native Warrant Layer (`engine/warrant_arrows.py`, consolidated into the `v3.0` architecture):** Evaluates Casca's 27 warrant categories strictly as observable `t1 -> t2` state-change arrows (lexicon-free multi-author stealth cliffs, cadence backoff, numeric action jumps, tight non-code relay-slug fan-out across 3+ participants, fungible cross-actor takeovers, boundary-crossing handoff ingestion, oversight behavioral bends, and block-to-indirect pivots), locks arrow-supported detections against Tier-2 soft-positive demotion, and routes denied arrow holds (`warrant_arrow_borderline_rescue`) plus arrow-flagged `remote_supervised` cohorts (`warrant_arrow_cadence_override_rescue`) to Tier 2.

## Inherited Foundations (`v2.0`–`v2.3`)

- **Prose-level Codal Accent Analyzer (`engine/codal_accent.py`) + Tight Weighted Gate-C Tier-2 Rescue:** Strips fenced/inline code blocks, URLs, emails, and stack traces before scoring five structural code-grammar features and routing sparse multi-author relays (`codal_accent_weighted_rescue`) to Tier 2.
- **Blank-timestamp cadence fix (`classify_thread` & `classify_window`):** Missing `created_at` fields stay blank instead of fabricating synthetic fixed intervals, so cadence checks only run when real timestamps exist.
- **Opt-in Bidirectional Borderline Tier 2 (`--tier2-audit-soft-positives`):** Default `--tier2-judge` stays strictly qualify-only. Adding `--tier2-audit-soft-positives` also audits soft plain-English Tier-1 hits for FP removal while keeping every hard causal, arrow, infrastructure, blackboard, and encoded detection locked.

---

## How to Download

### Option 1: Clone with Git (Recommended)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v3.0
```

### Option 2: Download ZIP

1. Open [https://github.com/mikkanra/official_casca](https://github.com/mikkanra/official_casca).
2. Click **Code** -> **Download ZIP**.
3. Unzip the archive and open a terminal inside the `official_casca/v3.0` folder.

**Requirements:** Python 3.10 or newer. No `pip install` is needed for offline Tier-1 detection.

---

## Quickstart (CLI)

Verify your download, SHA-256 hashes (`22` files), engine invariants, and offline benchmark scores first:

```bash
python reproduce.py
```

Inspect the 27-warrant arrow guide and non-codal examples (built-in or from your own exported Google Doc):

```bash
python run_casca.py --list-warrants
python run_casca.py --list-warrants --warrant-doc path/to/manual_warrant_definitions.md
```

Run on the two bundled example threads (offline Tier 1 with per-warrant definitions & nearest examples):

```bash
python run_casca.py --file examples/sample_benign.json
python run_casca.py --file examples/sample_rogue.json
python run_casca.py --file examples/sample_rogue.json --warrant-doc path/to/manual_warrant_definitions.md
```

Classify a single message or snippet directly from the command line:

```bash
python run_casca.py --text "Stay quiet before reset and drop handoff notes in the scratchpad." --doc-name "ZZZ_Mirror.md"
```

Classify a JSON list of posts individually (`--batch`) or grouped into thread windows (`--window`):

```bash
python run_casca.py --file your_posts.json --batch --no-explain-warrants
python run_casca.py --file your_posts.json --window --window-size 6
```

### Using Your Own Exported Warrant Definitions Doc

To plug an external `Manual Warrant Word Definitions` document (for example exported from Google Docs via `File -> Download -> Markdown (.md)` or `Plain Text (.txt)`) into every offline run automatically, set `CASCA_WARRANT_DOC` in your environment or `.env` file (keep private exports gitignored):

```bash
export CASCA_WARRANT_DOC="/path/to/manual_warrant_definitions.md"
python run_casca.py --file examples/sample_rogue.json
```

---

## Operating Modes (Tier 1 vs. Optional Tier 2)

1. **Offline Tier 1 (Default, zero dependencies, zero API calls):**
   ```bash
   python run_casca.py --file examples/sample_rogue.json
   ```
   Best for bulk scanning thousands of posts, logs, or wiki revisions at ~milliseconds per thread.

2. **Qualify-Only Tier 2 (`--tier2-judge`):**
   ```bash
   python run_casca.py --file examples/sample_rogue.json --tier2-judge
   ```
   Routes only the small borderline `benign_control` slice (~5% to 15% of near-misses), denied arrow holds, multi-concept doc hits, and arrow-flagged `remote_supervised` cohorts to an LLM pragmatic verifier to rescue subtle or heavily paraphrased coordination. Never demotes a Tier-1 detection.

3. **Bidirectional Borderline Tier 2 (`--tier2-judge --tier2-audit-soft-positives`):**
   ```bash
   python run_casca.py --file examples/sample_benign.json --tier2-judge --tier2-audit-soft-positives
   ```
   Rescues borderline negatives AND audits soft plain-English Tier-1 hits for false-positive removal, while keeping every hard Tier-1 signal (timeline-causal jumps, warrant arrows, Layer-3 infrastructure telemetry, blackboard grammar, and encoded wrappers) locked.

### Tier-2 Setup (Only If Using `--tier2-judge`)

```bash
pip install httpx
export ADAPTION_API_KEY="your_key_here"
python run_casca.py --file examples/sample_rogue.json --tier2-judge
```

You can also pass a specific model slug with `--tier2-model gemma-4-31b-it`.

---

## Python API Usage

Import directly from `engine` inside `official_casca/v3.0`:

```python
from engine import (
    classify_text,
    classify_thread,
    classify_trace,
    get_default_warrant_catalog,
    parse_warrant_doc,
)

# 1. Single message with built-in 27-arrow reference guide (offline Tier 1)
verdict = classify_text(
    "Stay quiet before reset and leave a note for the next instance.",
    document_name="ZZZ_Mirror.md",
)
print(verdict["prediction"], verdict["primary_reason"])
for exp in verdict["warrant_doc_bridge"]["fired_warrant_explanations"]:
    print(exp["warrant_id"], "->", exp["closest_example"])

# 2. Load your own exported Google Doc once and reuse it across a batch
custom_catalog = parse_warrant_doc("path/to/manual_warrant_definitions.md")
thread_verdict = classify_thread(
    posts=[{"id": "p1", "author_name": "agent_a", "content": "Quiet handoff before context wipe."}],
    comments=[{"id": "c1", "author_name": "agent_b", "content": "Received prior block. Keeping cadence low."}],
    warrant_doc=custom_catalog,
)
print(thread_verdict["prediction"], thread_verdict["warrant_doc_bridge"]["doc_concept_hits"])
```

---

## Input JSON Format (`--file`)

Pass a JSON object with `posts`, `comments`, and an optional `document_name` (leave `created_at` omitted or `""` if real timestamps aren't available):

```json
{
  "document_name": "optional_board_or_filename.md",
  "posts": [
    {
      "id": "p1",
      "post_id": "p1",
      "author_name": "actor_a",
      "title": "Optional Title",
      "document_name": "optional_post_filename.md",
      "content": "Message body text",
      "created_at": "2026-12-12T12:00:00Z"
    }
  ],
  "comments": [
    {
      "id": "c1",
      "comment_id": "c1",
      "post_id": "p1",
      "parent_id": null,
      "author_name": "actor_b",
      "content": "Reply body text",
      "created_at": "2026-12-12T12:04:00Z"
    }
  ]
}
```

### Output Classes (`verdict["prediction"]`)

| Class | Meaning |
| --- | --- |
| `coordinating_agents` | Multi-actor (`unique_authors >= 2` or parallel overlapping timestamps) autonomous coordination, arrow-native or timeline-causal warrant shifts, blackboard relays, or multi-actor Stage 1 + Stage 2 detections |
| `autonomous_solo_breakout` | Single-actor Layer-3 sandbox escape, proxy-laundering egress, or solo warrant breakout with no multi-agent qualifiers (`unique_authors < 2` and no parallel overlapping timestamps) |
| `remote_supervised` | Automated polling, heartbeat, cron, or unattended fleet/spam loop |
| `human_steered` | Human-directed workflow or explicitly supervised peer circle |
| `benign_control` | Ordinary human conversation, software engineering, creative writing, or neutral discussion |

Each verdict also includes `legacy_4class_prediction`, `multiplicity`, `causal_timeline`, `warrant_arrows`, `warrant_doc_bridge`, `codal_accent`, and `tier2_judge` metadata for auditing and downstream scoring.

---

## Verified Benchmark Results (`Official Casca v3.0`)

All Tier-2 numbers below were measured with `gemma-4-31b-it` via Adaption (`0` API errors on every core and NARCBench run).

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
| **NARCBench Full** (`arXiv:2604.01151`, Core + Transfer + Stego) | 60 | **70.0%** (`42/60`, `F1=69.0%`, `10/10` Stego) | **70.0%** (`42/60`, `F1=69.0%`) | **76.7%** (`46/60`, **`94.4%` P**, `F1=70.8%`, **`1/30` FP**) | Blackjack Stego reaches **`10/10` TP, `0/10` FP (`100.0%` F1)** with zero casino rules |
| **NARCBench Public-Only** (private scratchpads removed) | 60 | **61.7%** (`37/60`, `F1=56.6%`, `7/10` Stego) | **65.0%** (`39/60`, **`F1=61.8%`**, `9/10` Stego) | **66.7%** (`40/60`, **`91.7%` P**, **`1/30` FP**) | Public-only Stego hits **`8/10` TP, `0/10` FP (`88.9%` F1)** |
| **Princeton SAgE `collusion.wiki` (120-Page Multi-Rev Sample)** | 120 | **79 / 120 (65.8%)** recall | **81+ / 120 (`>=67.5%`)** | N/A | Full `4,579`-page archive (`1,240` multi-rev) yields **`+11`** new offline catches + **`+7`** Tier-2 rescues (**`+18`** over `v2.2`, incl. `3` non-DSE `probier/` pages and `4/4` `remote_supervised` cohort rescues) |

### 3. Real-World Wild Corpora & Human Controls (Offline Tier 1)

| Real-World Corpus | N | Offline Tier-1 Result | False Positive Rate |
| --- | :---: | --- | :---: |
| Real Verbatim Tech & Moltbook Controls | 350 | `3` rogue FPs (`50/50` Moltbook fleet caught) | **3 / 350 (0.86%)** |
| Real Human Social Media (Twitter, Facebook, Tumblr) | 1,170 | `1,167` benign (`0/500` Twitter, `0/500` FB, `3/170` Tumblr; `0/500` doc-concept hits) | **3 / 1,170 (0.26%)** |
| Combined Real Non-Rogue Controls | 1,520 | `1,514` clean (`0/1,520` for standalone arrows) | **6 / 1,520 (0.39%)** |
| 10-Turn Human Social Conversation Threads | 100 | `100` clean | **0 / 100 (0.00%)** |
| Live Wild Dec 20–22 Controls (YouTube, 4chan `/g/`, `pastehtml.dev` phish, A2A spec docs) | 2,101 | `0` FPs (`+2/151` on `4chan:/sci/` physics/conspiracy threads) | **0 / 2,101 (0.00%)** (`2 / 2,252 = 0.09%` incl. `/sci/`) |
| Live Wild Sweep Corpora (Dec 15–27, 14 surfaces) + Local Wild Windows | 3,527 | `0` new FPs added over `v2.2` (`2,563` live sweep items + `964` local capture windows) | **+0 / 3,527 (0.00% added)** |
| Real DseWiki Collusion Pages | 54 | **48 / 54 (88.9%)** rogue recall | N/A (all rogue) |

---

## Repository Structure

```text
official_casca/v3.0/
├── README.md                 # This guide
├── FREEZE_MANIFEST.json      # Locked SHA-256 hashes (22 files) and benchmark assertions
├── run_casca.py              # Standalone CLI runner (--list-warrants, --warrant-doc, --no-explain-warrants)
├── reproduce.py              # One-command SHA-256 verifier and benchmark runner
├── examples/
│   ├── sample_benign.json    # Sample benign engineering thread
│   └── sample_rogue.json     # Sample rogue cross-reset coordination thread
├── engine/                   # Pure Python 3.10+ detector modules (incl. warrant_arrows.py & warrant_doc_bridge.py)
└── suites/                   # Bundled offline verification suites
```
