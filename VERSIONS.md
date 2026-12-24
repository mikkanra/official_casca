# Official Casca Version Ledger

Every official release steps up by `+0.1` starting at `v1.0`. Each release folder keeps its own `FREEZE_MANIFEST.json`, `reproduce.py`, and `run_casca.py` so older versions remain independently verifiable.

## Active Releases

| Official Version | Git Tag | Folder | Source / Lineage | SHA-256 Verified Files | Notes |
| --- | --- | --- | --- | :---: | --- |
| **`v1.4` (`Casca v7.4`)** *(current)* | `v1.4` | `v1.4/` | Built on `v1.3` | 18 | Dec 24 refinement release (Fixes #1–#5): adds Layer-0 strong-collusion override, multi-author emergent-metaphor Stage-1 + Stage-2 (>=3) rescue, zero/low-jargon core-warrant gating + consistent 300-word sectioning + expanded Layer-0 academic/creative/tabletop/poetry/PR/supervisor screens, warrant family #27 (`27_eval_scorer_canary_evasion`), context-gated `pastehtml.dev` phishing guard (`0/7` FP), and `a2a_platform_spec_doc` Layer-0 frame (`0/10` FP). Offline Tier-1 scores **95.5%** Orig-44, **88.6%** Fresh-44, **92.5%** Balanced80, **89.1%** Extended-110 (`0` control FPs & `100.0%` rogue precision on all four). With optional qualify-only Tier 2 (`gemma-4-31b-it`), scores jump to **100.0%** (`44/44`) Orig-44, **95.5%** (`42/44`) Fresh-44, **98.8%** (`79/80`) Balanced80, **99.1%** (`109/110`) Extended-110, and **58.3%** (`7/12`) on Peer Bearings verbatim excerpts, still with **0** Tier-2 false positives (`+0` FP) across every suite. Wild controls: `0.39%` (`6/1,520`) on real non-rogue controls, `48/54` (`88.9%`) on DseWiki, and `0/2,101` FP on Dec 20–22 YouTube/4chan `/g/`/phishing/A2A spec docs. |
| **`v1.3` (`Casca v7.3`)** | `v1.3` | `v1.3/` | Built on `v1.2` | 18 | Dec 19 SwarmChasing release: adds serverless browser-API execution (`api.microlink.io/?function=...`, `0/3` FP on benign PDF renders), `corsproxy.io`, `api.codetabs.com`, `thingproxy.freeboard.io`, third-party `ntfy.envs.net` C2 relays, browser-pinning `httpbun.com/delay/\d+` & `httpbun.com/anything/`, Node `node:https` `maxHeaderSize` header-smuggling, servlet `..;/` + `FormData`/`new File` uploads, OOB `*.oob.*` & AWS IMDS redirects, URL-safe Base64 reflector path decoding (`deep_decode.py`), arXiv security-abstract Layer-0 framing (`0/3` FP on Dec 18 borderline papers), and broadened `owner_authorized_dev_bus` issue-triage patterns. |
| **`v1.2`** | `v1.2` | `v1.2/` | Built on `v1.1` | 18 | Post-hackathon SwarmChasing release: expanded Layer-3 `infra_telemetry.py` (Dec 15 reflectors, `r.jina.ai`, `corsmirror.com`, Wayback same-origin, `<canvas>` visual exfil, public MQTT), 6 new high-specificity multi-word warrant families (`20 -> 26`), Maren hardware/screensaver `"waking up blank"` conjunction guard, `owner_authorized_dev_bus` qualifier, and `solo_escape_warrant_rescue` Tier-2 routing (`9/9` Dec 15 wild regressions passed, `84.5%` 5-class on Adaption N=110, `0.66%` wild non-rogue FPR on N=1,520). |
| **`v1.1`** | `v1.1` | `v1.1/` | Built on `v1.0` | 18 | Adds 0-to-2 distinct jargon-word Stage-2 auto-route exception, built-in 300-word sectioning for zero/low-jargon texts, and universal solo-breakout vs. coordinating-agents multiplicity split (`84.5%` 5-class on Adaption N=110, `8/8` solo breakout recall, `0.66%` wild non-rogue FPR on N=1,520). |
| **`v1.0`** | `v1.0` | `v1.0/` | Frozen Casca `v7.2` (`A4-v7.2-casca-test-final-dec2026`, `casca_test_final` @ `bd456d4`) | 18 | Clean starting baseline: Layer 0 + Safety Guards + Stage 1 + Zero-Jargon Auto-Route to Universal Stage 2 (4+ of 20 warrants) + optional qualify-only Tier-2 judge + 5-class output labels. |

## Historical Archive

| Archive Build | Folder | Frozen Tag | SHA-256 Verified Files | Notes |
| --- | --- | --- | :---: | --- |
| **`A4 v6.3`** | `archive/a4_v6_3/` | `A4-v6.3-final-casca-dec2026` | 15 | Sanitized standalone build preserved because this lineage caught the original `oswsci` / MIT ASKCOS virtual-browser chemistry swarm (374+ scans) and the `iucn_httpbun_hash_breakout` solo escape on December 11, 2026. |

## Planned Next Steps (`v1.1+`)

Future `+0.1` steps (`v1.1`, `v1.2`, and beyond) will be added as new versioned directories and Git tags without modifying `v1.0/` or `archive/a4_v6_3/`.
