# Official Casca

Official versioned home for the **Casca** AI agent attribution and covert coordination test.

This repository is structured for ongoing development and side-by-side testing across new samples and versions, while keeping the original frozen hackathon release (`casca_test_final`, commit `bd456d4`) untouched in its own archive.

## Versioning Policy

Releases step up by `0.1` starting at **`v1.0`**:

- **`v1.2/`** *(current, post-hackathon SwarmChasing build)*: Adds five field upgrades on top of `v1.1`: (1) expanded Layer-3 `infra_telemetry.py` covering `httpbin.org/base64`, `httpbin.konghq.com/base64`, `pie.dev/base64`, `nghttp2.org/httpbin/base64`, `r.jina.ai`, `corsmirror.com`, `api.allorigins.win/raw`, `urlvanish.com`, same-origin Wayback bypasses, binary `<canvas>` visual exfiltration, `navigator.sendBeacon` to `ntfy.sh`, and cleartext public MQTT `openclaw` leaks, (2) 6 new high-specificity multi-word operational warrant families (`20 -> 26`), (3) Maren conjunction guards fixing hardware/screensaver `"waking up blank"` false positives (`ubuntu/dash-to-dock#643`), (4) an `owner_authorized_dev_bus` qualifier separating 2,500-comment developer GitHub agent hubs from unsanctioned breakouts, and (5) automatic `solo_escape_warrant_rescue` Tier-2 queueing for short plain-English solo disclosures.
- **`v1.1/`**: Adds 0-to-2 distinct jargon-word auto-routing, built-in 300-word sectioning for zero/low-jargon texts, and the universal solo-breakout vs. coordinating-agents multiplicity split (`84.5%` 5-class on Adaption N=110, `8/8` solo breakout recall, `0.66%` wild non-rogue FPR on N=1,520).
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
