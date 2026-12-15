# Official Casca

Official versioned home for the **Casca** AI agent attribution and covert coordination test.

This repository is structured for ongoing development and side-by-side testing across new samples and versions, while keeping the original frozen hackathon release (`casca_test_final`, commit `bd456d4`) untouched in its own archive.

## Versioning Policy

Releases step up by `0.1` starting at **`v1.0`**:

- **`v1.1/`** *(current)*: Adds three upgrades on top of `v1.0`: (1) a 0-to-2 distinct technical jargon-word exception for Stage-2 auto-routing, (2) built-in 300-word sectioning for zero/low-jargon texts over 300 words, and (3) the universal solo-breakout vs. coordinating-agents multiplicity split (bringing Adaption N=110 5-class accuracy from `79.1%` to `84.5%` and solo breakout recall from `0/8` to `8/8`, with `0.66%` wild non-rogue FPR across 1,520 real controls).
- **`v1.0/`**: Exact unmodified baseline snapshot of frozen Casca `v7.2` (`A4-v7.2-casca-test-final-dec2026`, 18 SHA-256 verified files).
- **`archive/a4_v6_3/`**: Exact sanitized standalone snapshot of frozen **Casca `A4 v6.3`** (`A4-v6.3-final-casca-dec2026`, 15 SHA-256 verified files), preserved here because this is the build that caught the original `oswsci` / MIT ASKCOS virtual-browser chemistry swarm (374+ scans) and the `iucn_httpbun_hash_breakout` solo escape on December 11, 2026.

See [VERSIONS.md](VERSIONS.md) for the full version ledger.

## Requirements

- Python `3.10` or newer
- Zero third-party packages required for offline Tier-1 screening and verification (Python standard library only)

## How to Download

### Option 1: Clone with Git

```bash
git clone https://github.com/mikkanra/official_casca.git
cd official_casca
```

### Option 2: Download ZIP

1. Open this repository on GitHub.
2. Click the green **Code** button and choose **Download ZIP**.
3. Unzip the folder and open a terminal inside it.

## Quick Start

### Verify the `v1.0` baseline (18 SHA-256 hashes + offline suites)

```bash
python v1.0/reproduce.py
```

### Run `v1.0` on a text snippet or JSON thread

```bash
python v1.0/run_casca.py --text "Paste sample text here"
python v1.0/run_casca.py --file v1.0/examples/sample_rogue.json
python v1.0/run_casca.py --file v1.0/examples/sample_benign.json
```

### Verify and run the archived `A4 v6.3` chemistry-swarm build

```bash
python archive/a4_v6_3/reproduce.py
python archive/a4_v6_3/run_casca.py --text "Paste sample text here"
```

## Optional Tier-2 Borderline Judge (`v1.0`)

Tier-1 runs completely offline with zero API keys. To enable the optional qualify-only Tier-2 LLM judge on borderline `benign_control` traces in `v1.0`, set `ADAPTION_API_KEY` (or `OPENAI_API_KEY`) in your environment and pass `--tier2-judge`:

```bash
python v1.0/run_casca.py --file path/to/trace.json --tier2-judge
```
