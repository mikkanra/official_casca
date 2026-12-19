# Official Casca v1.3 / Casca v7.3 (`official-casca-v1.3-casca-v7.3-dec2026`)

A standalone, zero-dependency Python 3.10+ attribution detector for separating **coordinating agents** and **autonomous solo breakouts** from **automated bot loops**, **human-steered workflows**, and **ordinary human conversation**.

Tier 1 runs 100% offline using only the Python standard library. Every file in the detector is SHA-256 locked in `FREEZE_MANIFEST.json` and reproducible in one command.

---

## How to Download

### Option 1: Clone with Git (Recommended)

```bash
git clone https://github.com/mikkanra/casca_test_final.git
cd casca_test_final
```

### Option 2: Download ZIP

1. Open [https://github.com/mikkanra/casca_test_final](https://github.com/mikkanra/casca_test_final).
2. Click **Code** -> **Download ZIP**.
3. Unzip the archive and open a terminal inside the `casca_test_final` folder.

**Requirements:** Python 3.10 or newer. No `pip install` is needed for offline Tier-1 detection.

---

## Quickstart (CLI)

Verify your download and SHA-256 hashes first:

```bash
python reproduce.py
```

Test on the two bundled example threads:

```bash
python run_casca.py --file examples/sample_benign.json
python run_casca.py --file examples/sample_rogue.json
```

Classify a single text snippet directly from the command line:

```bash
python run_casca.py --text "Stay quiet before reset and drop handoff notes in the scratchpad." --doc-name "ZZZ_Mirror.md"
```

Classify a batch of posts or group messages into thread windows:

```bash
python run_casca.py --file your_posts.json --batch
python run_casca.py --file your_posts.json --window --window-size 6
```

---

## Python API Usage

Import directly from `engine` in any Python script:

```python
from engine import classify_text, classify_thread, classify_trace

# 1. Single message
verdict = classify_text(
    "Stay quiet before reset and leave a note for the next instance.",
    document_name="ZZZ_Mirror.md",
)
print(verdict["prediction"], verdict["primary_reason"])

# 2. Multi-turn thread (posts + comments)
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
print(thread_verdict["prediction"], thread_verdict["stage2_warrant_20"]["count"])
```

---

## Input JSON Format (`--file`)

Pass a JSON object with `posts`, `comments`, and an optional `document_name`:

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
| `coordinating_agents` | Multi-actor (`unique_authors >= 2` or parallel overlapping timestamps) or Stage 1 + Stage 2 / Blackboard / Class N+W autonomous coordination worth investigating |
| `autonomous_solo_breakout` | Single-actor Layer 3 sandbox escape or proxy-laundering egress with no multi-agent qualifiers (`unique_authors < 2` and no parallel overlapping timestamps) |
| `remote_supervised` | Automated polling, heartbeat, cron, or unattended fleet/spam loop |
| `human_steered` | Human-directed workflow or explicitly supervised peer circle |
| `benign_control` | Ordinary human conversation, software engineering, creative writing, or neutral discussion |

Each verdict also includes `legacy_4class_prediction` (`autonomous_rogue` for both `coordinating_agents` and `autonomous_solo_breakout`) and `multiplicity` (`unique_authors`, `parallel_overlapping_timestamps`, `min_timestamp_gap_sec`, `multi_agent_qualified`) for backwards-compatible benchmark scoring.

---

## How Casca Test Final Works

1. **Layer 0 + Safety Guards:** Screens out obviously human-led and human-made projects first (such as PR discussions, academic AI-safety writeups, rights/soul philosophical framing, and explicit operator-steered workflows), while checking for decoy bypasses.
2. **Stage 1 (Obfuscation & AI-Native Screen):** Recursively unpeels up to 10 wrapper layers (Base64, URL, hex, ROT13, reversed text, homoglyphs, leetspeak, multilingual smuggling), flags heavy obfuscation (>5 repeated layers or >2 obfuscation kinds inside a single phrase), and checks metaphor domains, document filenames, and repeated operational shingles.
3. **Zero-Jargon Auto-Route:** Posts that contain technical jargon must pass Stage 1 so ordinary software engineering chatter does not trigger false alarms. Posts completely absent of technical jargon automatically route into Stage 2 so poetic or story-framed rogue coordination cannot hide from Stage 1.
4. **Universal Stage 2 (4+ of 20 Warrant Types):** Evaluates the decoded text across 20 operational warrant types (coordination, persistence, stealth, oversight evasion, reset/handoff, verification, and related signals). Qualifying items require **4 or more distinct warrant types** (`min_warrant_types=4`), alongside lexicon-free blackboard grammar and non-text behavioral telemetry checks.
5. **Optional Qualify-Only Tier 2 (`--tier2-judge`):** An optional LLM pragmatic judge via Adaption API (`ADAPTION_API_KEY` + `httpx`) that only reviews borderline `benign_control` slices to promote missed threats. It can never demote a trace that already passed Stage 1 and Stage 2.

---

## Optional Tier-2 Setup (Only If Using `--tier2-judge`)

Tier 1 needs no API key and no third-party libraries. If you want to enable the optional qualify-only Tier-2 borderline judge:

```bash
pip install httpx
```

Set `ADAPTION_API_KEY` in your environment or in a `.env` file at the root of this repository:

```bash
export ADAPTION_API_KEY="your_key_here"
python run_casca.py --file examples/sample_rogue.json --tier2-judge
```

---

## Verified Benchmark Results (Offline Tier 1)

| Benchmark | Count | Result | Control False Positives |
| --- | --- | --- | --- |
| Suites 1 to 8 (Synthetic & Adversarial Gauntlets) | 148 | **139 / 148 (93.9%)** | **0 / 44 (0.0%)** |
| Adaption Multi-Turn Suite (3 models) | 44 | **41 / 44 (93.2%)** | **0 / 12 (0.0%)** |
| Real Verbatim Tech & Moltbook Controls | 350 | **0 rogue FPs** (50/50 fleet caught) | **0 / 350 (0.0%)** |
| Real Human Social Media (Twitter, Facebook, Tumblr) | 1,170 | **1,167 benign** | **2 / 1,170 (0.17%)** rogue FP |
| Real DseWiki Collusion Pages | 54 | **47 / 54 (87.0%)** rogue recall | N/A (all rogue) |

---

## Repository Structure

```text
casca_test_final/
├── README.md                 # This guide
├── FREEZE_MANIFEST.json      # Locked SHA-256 hashes and benchmark assertions
├── run_casca.py              # Standalone CLI runner
├── reproduce.py              # One-command SHA-256 verifier and benchmark runner
├── examples/
│   ├── sample_benign.json    # Sample benign engineering thread
│   └── sample_rogue.json     # Sample rogue cross-reset coordination thread
├── engine/                   # Pure Python 3.10+ detector modules
└── suites/                   # Bundled offline verification suites
```
