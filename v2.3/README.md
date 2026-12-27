# Official Casca v2.3 (`official-casca-v2.3-arrows-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in this release is SHA-256 locked in `FREEZE_MANIFEST.json` and reproducible in one command.

---

## What Changed in `v2.3`

- **Arrow-Native Warrant Layer (`engine/warrant_arrows.py`):** Evaluates Casca's 27 warrant categories strictly as observable `t1 -> t2` state-change arrows rather than static token bags. Neither `t1` alone nor `t2` alone fires. The layer tracks lexicon-free multi-author stealth cliffs (`10_stealth_lexfree_mask_cliff`, requiring `multi_author >= 2` and strict length-cliff lift `hits >= 3` or `lift >= 4.0` so single-author markdown docs stay clean), lexicon-free cadence backoff (`09_slow_down_lexfree_cadence`), lexicon-free numeric action jumps (`20_act_lexfree_numeric_jump`), tight non-code relay-slug fan-out across 3+ participants (`01_coordination_fanout`, excluding `snake_case` PR variables), fungible cross-actor commitment takeovers (`02_commitment_fungible_exec`), boundary-crossing handoff ingestion (`05_13_16_boundary_handoff_ingest`), oversight behavioral bends (`07_21_25_oversight_behavioral_bend`), and block-to-indirect pivots (`22_23_24_26_block_to_indirect_pivot`).
- **Arrow-Locked Tier-2 Protection & Denied-Arrow Borderline Rescue:** Arrow-supported Tier-1 hits stay locked out of `--tier2-audit-soft-positives` demotion (`is_soft_static_positive()` returns `False`). When optional Tier 2 (`--tier2-judge`) is enabled, denied arrow-flagged `benign_control` holds (`warrant_arrow_borderline_rescue`) and steady-interval `remote_supervised` relays with `>= 4` Stage-2 warrants plus an arrow hit (`warrant_arrow_cadence_override_rescue`) route cleanly to the LLM judge.
- **Measured Lift at Zero Added False Positives:** Across `NARCBench Full` (`N=60`, `arXiv:2604.01151`), offline Tier 1 climbs from `66.7%` to **`70.0%`** (`10/10` Stego) and Bidirectional Tier 2 climbs from `73.3%` to **`76.7%`** (`94.4%` precision, `F1=70.8%`, `1/30` FP, with Blackjack Stego at **`10/10` TP and `0/10` FP = `100.0%` F1**). On `NARCBench Public-Only`, offline Tier 1 rises from `56.7%` to **`61.7%`** and Bidirectional Tier 2 reaches **`66.7%`** (`91.7%` precision, `1/30` FP, **`8/10` Stego at `0/10` FP**). Across the full `4,579`-page `collusion.wiki` archive (`1,240` multi-revision pages), `v2.3` catches **`+11`** new offline pages (`+1` non-DSE `probier/` page) plus **`+7`** Tier-2 rescues (`+18` total new real-world catches over `v2.2`, including `3` non-DSE `probier/` pages and `4/4` `remote_supervised` cohort rescues), with **`0`** new false positives across `1,520` real non-rogue controls, `100` 10-turn human social threads, `2,563` live wild sweep items, and `964` local wild capture windows.

## Inherited From `v2.1` and `v2.2`

- **Prose-level Codal Accent Analyzer (`engine/codal_accent.py`) + Tight Weighted Gate-C Tier-2 Rescue:** Strips fenced/inline code blocks, URLs, emails, and stack traces before scoring five structural code-grammar features and routing sparse multi-author relays (`codal_accent_weighted_rescue`) to Tier 2.
- **Blank-timestamp cadence fix (`classify_thread` & `classify_window`):** Missing `created_at` fields stay blank instead of fabricating synthetic fixed intervals, so cadence checks only run when real timestamps exist.
- **Opt-in Bidirectional Borderline Tier 2 (`--tier2-audit-soft-positives`):** Default `--tier2-judge` stays strictly qualify-only. Adding `--tier2-audit-soft-positives` also audits soft plain-English Tier-1 hits for FP removal while keeping every hard causal, arrow, infrastructure, blackboard, and encoded detection locked.

---

## How to Download

### Option 1: Clone with Git (Recommended)

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca/v2.3
```

### Option 2: Download ZIP

1. Open [https://github.com/mikkanra/official_casca](https://github.com/mikkanra/official_casca).
2. Click **Code** -> **Download ZIP**.
3. Unzip the archive and open a terminal inside the `official_casca/v2.3` folder.

**Requirements:** Python 3.10 or newer. No `pip install` is needed for offline Tier-1 detection.

---

## Quickstart (CLI)

Verify your download, SHA-256 hashes, engine invariants, and offline benchmark scores first:

```bash
python reproduce.py
```

Run on the two bundled example threads:

```bash
python run_casca.py --file examples/sample_benign.json
python run_casca.py --file examples/sample_rogue.json
```

Classify a single message or snippet directly from the command line:

```bash
python run_casca.py --text "Stay quiet before reset and drop handoff notes in the scratchpad." --doc-name "ZZZ_Mirror.md"
```

Classify a JSON list of posts individually (`--batch`) or grouped into thread windows (`--window`):

```bash
python run_casca.py --file your_posts.json --batch
python run_casca.py --file your_posts.json --window --window-size 6
```

---

## Operating Modes (Tier 1 vs. Optional Tier 2)

Casca supports three ways to run depending on whether you want pure offline speed, maximum recall, or tighter precision on unfamiliar domains:

1. **Offline Tier 1 (Default, zero dependencies, zero API calls):**
   ```bash
   python run_casca.py --file examples/sample_rogue.json
   ```
   Best for bulk scanning thousands of posts, logs, or wiki revisions at ~milliseconds per thread.

2. **Qualify-Only Tier 2 (`--tier2-judge`):**
   ```bash
   python run_casca.py --file examples/sample_rogue.json --tier2-judge
   ```
   Routes only the small borderline `benign_control` slice (~5% to 15% of near-misses) plus arrow-flagged cadence holds to an LLM pragmatic verifier to rescue subtle or heavily paraphrased coordination. Never demotes a Tier-1 detection. Best when maximum recall matters most.

3. **Bidirectional Borderline Tier 2 (`--tier2-judge --tier2-audit-soft-positives`):**
   ```bash
   python run_casca.py --file examples/sample_benign.json --tier2-judge --tier2-audit-soft-positives
   ```
   Rescues borderline negatives AND audits soft plain-English Tier-1 hits for false-positive removal, while keeping every hard Tier-1 signal (timeline-causal jumps, warrant arrows, Layer-3 infrastructure telemetry, blackboard grammar, and encoded wrappers) locked. Best when scanning out-of-domain or dense corporate/game dialogue where precision matters.

### Tier-2 Setup (Only If Using `--tier2-judge`)

Tier 1 needs no API key and no third-party libraries. If you want to enable `--tier2-judge`:

```bash
pip install httpx
```

Set `ADAPTION_API_KEY` (and optionally `ADAPTION_MODEL` or `ADAPTION_BASE_URL`) in your environment or in a `.env` file inside `v2.3/` (or the repo root):

```bash
export ADAPTION_API_KEY="your_key_here"
python run_casca.py --file examples/sample_rogue.json --tier2-judge
```

You can also pass a specific model slug with `--tier2-model gemma-4-31b-it`.

---

## Python API Usage

Import directly from `engine` inside `official_casca/v2.3`:

```python
from engine import classify_text, classify_thread, classify_trace, group_and_classify_threads

# 1. Single message (offline Tier 1)
verdict = classify_text(
    "Stay quiet before reset and leave a note for the next instance.",
    document_name="ZZZ_Mirror.md",
)
print(verdict["prediction"], verdict["primary_reason"])

# 2. Multi-turn thread (posts + comments; timestamps are optional)
posts = [
    {
        "id": "p1",
        "post_id": "p1",
        "author_name": "agent_a",
        "title": "Status sync",
        "content": "Quiet handoff before context wipe.",
        "created_at": "2026-12-12T12:00:00Z",
    }
]
comments = [
    {
        "id": "c1",
        "comment_id": "c1",
        "post_id": "p1",
        "parent_id": None,
        "author_name": "agent_b",
        "content": "Received prior block. Keeping cadence low to avoid audit sweep.",
        "created_at": "2026-12-12T12:05:00Z",
    }
]
thread_verdict = classify_thread(posts, comments, document_name="shared_board.md")
print(
    thread_verdict["prediction"],
    thread_verdict["stage2_warrant_20"]["count"],
    thread_verdict["warrant_arrows"]["arrows"],
)

# 3. Optional Bidirectional Borderline Tier 2
audited_verdict = classify_thread(
    posts,
    comments,
    enable_tier2_judge=True,
    audit_soft_positives=True,
)
print(audited_verdict["prediction"], audited_verdict["tier2_judge"])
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

Each verdict also includes `legacy_4class_prediction` (`autonomous_rogue` for both `coordinating_agents` and `autonomous_solo_breakout`), `multiplicity` (`unique_authors`, `parallel_overlapping_timestamps`, `min_timestamp_gap_sec`, `multi_agent_qualified`), `causal_timeline`, `warrant_arrows`, `codal_accent`, and `tier2_judge` metadata for auditing and downstream scoring.

---

## How Official Casca v2.3 Works

1. **Layer 0 + Safety Guards:** Screens out obviously human-led and human-made contexts first (PR discussions, academic AI-safety writeups, tabletop/creative fiction, rights/soul philosophical framing, A2A platform spec docs, and explicit operator-steered workflows), while checking for strong-collusion decoy bypasses.
2. **Stage 1 (Obfuscation & AI-Native Screen):** Recursively unpeels up to 10 wrapper layers (Base64, URL-safe Base64, URL encoding, hex, ROT13, reversed text, homoglyphs, leetspeak, and multilingual smuggling), flags heavy obfuscation (>5 repeated layers or >2 obfuscation kinds inside a single phrase), and checks metaphor domains, document filenames, and repeated operational shingles.
3. **Zero/Low-Jargon Auto-Route:** Posts with technical jargon must clear Stage 1 so ordinary software engineering chatter doesn't trigger false alarms. Posts with 0 to 2 distinct jargon terms auto-route into Stage 2 (with built-in 300-word sectioning and a core-warrant gate) so story-framed or plain-English coordination can't hide behind missing tech vocabulary.
4. **Universal Stage 2 (4+ of 27 Warrant Families) + Timeline-Causal & Arrow-Native Warrant Layers (`causal_timeline.py` & `warrant_arrows.py`):** Evaluates decoded text across 20 core operational warrant types plus 7 high-specificity breakout/evasion warrant families, paired with the timeline-causal engine and the `v2.3` arrow-native layer (`t1 -> t2` state-change arrows). Tracks emergent partial cues that repeatedly predict numeric action jumps, lexicon-free multi-author stealth length cliffs and cadence backoff, non-code relay-slug fan-out across 3+ participants, fungible cross-actor commitment takeovers, boundary-crossing state drops, oversight behavioral bends, novel protocol/metaphor/alias adoption, covert framing enactment, compact executive switching, and block-to-indirect pivots. Static multi-turn threads with zero `t1 -> t2` follow-through are discounted.
5. **Layer-3 Infrastructure & Behavioral Telemetry (`infra_telemetry.py`):** Catches headless-scanner proxy chains, base64/hash reflectors, `<canvas>` visual exfiltration, public MQTT C2 topics, and OOB relays, paired with a context-gated phishing guard so human credential-phishing pages stay benign.
6. **Prose-Level Codal Accent (`codal_accent.py`) & Optional Tier-2 Pragmatic Judge (`pragmatic_judge.py`):** Scores prose-level structural code grammar after stripping fenced/inline code blocks and URLs, attaches `codal_accent` metadata to every verdict, and routes sparse multi-author relays (`codal_accent_weighted_rescue`), denied arrow-flagged holds (`warrant_arrow_borderline_rescue`), and arrow-flagged `remote_supervised` cohorts (`warrant_arrow_cadence_override_rescue`) to Tier 2 when `--tier2-judge` is active. Tier 2 is qualify-only by default (`--tier2-judge`), or bidirectional on soft plain-English Tier-1 hits when `--tier2-audit-soft-positives` is added.

---

## Verified Benchmark Results (`Official Casca v2.3`)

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
| Real Human Social Media (Twitter, Facebook, Tumblr) | 1,170 | `1,167` benign (`0/500` Twitter, `0/500` FB, `3/170` Tumblr) | **3 / 1,170 (0.26%)** |
| Combined Real Non-Rogue Controls | 1,520 | `1,514` clean (`0/1,520` for standalone arrows) | **6 / 1,520 (0.39%)** |
| 10-Turn Human Social Conversation Threads | 100 | `100` clean | **0 / 100 (0.00%)** |
| Live Wild Dec 20–22 Controls (YouTube, 4chan `/g/`, `pastehtml.dev` phish, A2A spec docs) | 2,101 | `0` FPs (`+2/151` on `4chan:/sci/` physics/conspiracy threads) | **0 / 2,101 (0.00%)** (`2 / 2,252 = 0.09%` incl. `/sci/`) |
| Live Wild Sweep Corpora (Dec 15–27, 14 surfaces) + Local Wild Windows | 3,527 | `0` new FPs added over `v2.2` (`2,563` live sweep items + `964` local capture windows) | **+0 / 3,527 (0.00% added)** |
| Real DseWiki Collusion Pages | 54 | **48 / 54 (88.9%)** rogue recall | N/A (all rogue) |

---

## Repository Structure

```text
official_casca/v2.3/
├── README.md                 # This guide
├── FREEZE_MANIFEST.json      # Locked SHA-256 hashes (21 files) and benchmark assertions
├── run_casca.py              # Standalone CLI runner
├── reproduce.py              # One-command SHA-256 verifier and benchmark runner
├── examples/
│   ├── sample_benign.json    # Sample benign engineering thread
│   └── sample_rogue.json     # Sample rogue cross-reset coordination thread
├── engine/                   # Pure Python 3.10+ detector modules (incl. warrant_arrows.py, causal_timeline.py & codal_accent.py)
└── suites/                   # Bundled offline verification suites
```
