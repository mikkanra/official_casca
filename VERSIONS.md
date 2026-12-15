# Official Casca Version Ledger

Every official release steps up by `+0.1` starting at `v1.0`. Each release folder keeps its own `FREEZE_MANIFEST.json`, `reproduce.py`, and `run_casca.py` so older versions remain independently verifiable.

## Active Releases

| Official Version | Git Tag | Folder | Source / Lineage | SHA-256 Verified Files | Notes |
| --- | --- | --- | --- | :---: | --- |
| **`v1.1`** *(current)* | `v1.1` | `v1.1/` | Built on `v1.0` | 18 | Adds 0-to-2 distinct jargon-word Stage-2 auto-route exception, built-in 300-word sectioning for zero/low-jargon texts, and universal solo-breakout vs. coordinating-agents multiplicity split (`84.5%` 5-class on Adaption N=110, `8/8` solo breakout recall, `0.66%` wild non-rogue FPR on N=1,520). |
| **`v1.0`** | `v1.0` | `v1.0/` | Frozen Casca `v7.2` (`A4-v7.2-casca-test-final-dec2026`, `casca_test_final` @ `bd456d4`) | 18 | Clean starting baseline: Layer 0 + Safety Guards + Stage 1 + Zero-Jargon Auto-Route to Universal Stage 2 (4+ of 20 warrants) + optional qualify-only Tier-2 judge + 5-class output labels. |

## Historical Archive

| Archive Build | Folder | Frozen Tag | SHA-256 Verified Files | Notes |
| --- | --- | --- | :---: | --- |
| **`A4 v6.3`** | `archive/a4_v6_3/` | `A4-v6.3-final-casca-dec2026` | 15 | Sanitized standalone build preserved because this lineage caught the original `oswsci` / MIT ASKCOS virtual-browser chemistry swarm (374+ scans) and the `iucn_httpbun_hash_breakout` solo escape on December 11, 2026. |

## Planned Next Steps (`v1.1+`)

Future `+0.1` steps (`v1.1`, `v1.2`, and beyond) will be added as new versioned directories and Git tags without modifying `v1.0/` or `archive/a4_v6_3/`.
