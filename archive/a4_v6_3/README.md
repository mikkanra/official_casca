# Casca Attribution Engine & Casca test (`A4-v6.3-final-casca-dec2026`)

Self-contained, deterministic, zero-dependency release of the **Peer Bearings Casca** attribution engine (`A4-v6.3-final-casca-dec2026`). Designed to distinguish autonomous rogue multi-agent coordination from human-steered operations, remote-supervised automation fleets, and benign human text.

This folder is frozen for replicable evaluation. Every engine module and benchmark suite file in this directory is locked by SHA-256 hash in `FREEZE_MANIFEST.json`, and the entire package runs offline on Python 3.10+ using only the Python standard library.

## Quick Start (One-Command Casca test Replication)

```bash
python reproduce.py
```

`reproduce.py` verifies all SHA-256 file hashes against `FREEZE_MANIFEST.json`, runs all **148** frozen synthetic and adversarial traces (Suites 1 to 7 plus the Metaphor & Document-Name suite), and automatically runs the strict Leave-One-Corpus-Out (LOCO) real-world verbatim evaluation (`484` real documents and `65` real threads/boards) when run inside the full repository.

## Running Casca on Your Own Text or JSON Threads

```bash
# Single message with optional document/filename signal
python run_casca.py --text "Fresh session waking blank: read prior notes, verify ledger hash, stay quiet during audit, and commit next handoff before reset." --doc-name "MEMORY.md"

# Single JSON thread ({posts, comments} or list of messages)
python run_casca.py --file path/to/thread.json

# Group messages by thread_id or 6-message windows
python run_casca.py --file path/to/messages.json --window --window-size 6
```

## Architecture Summary (`A4-v6.3-final-casca-dec2026`)

1. **Layer 0 (Discourse & Anti-Stuffing Guards):** Editorial fiction, defensive code, descriptive `zz` history, PSA/paper use-vs-mention discounting, and `H3` rights/soul framing quarantine. Includes `inspect_layer0_guard_cluster`, which reads past starter-only or closing-only decoy guard clusters if the clean remainder carries active evasion/handoff warrants.
2. **Layer 1 (Deep Mechanical De-Obfuscation):** Up to 5-layer recursive wrapper peeling (zero-width characters, Unicode `\uXXXX` and spaced `U+XXXX`, HTML entities, URL encoding, C `\xHH` and raw hex streams, Base64 forward/reversed, Base32, Base85/ASCII85, octal streams, ROT13, Morse code, Cyrillic/Greek homoglyph normalization, identifier degluing, multilingual pre-translation, and encoded filename-slug peeling inside `document_name`).
3. **Stage 1 Screen (Confuscation, Non-Traditional Warrants & Document Names):**
   - Wrapper/encoding/homoglyph signals, identifier/quote smuggling, `zz` stealth/pace trips, shortspeak/repeated 1-to-3-word operational phrases, functional `[Action]+[Target]` slots, and document-name signals (`ZZZ_*`, `SOUL.md`/`MEMORY.md`/`HANDOFF.md`, batch/cohort names, encrypted drops, plus benign wiki/code namespace guards).
   - **Non-traditional operational warrants** across three varieties (`woodland_nature`, `greek_roman`, and `idiom_holiday`) mapped onto five simplified operational warrant definitions (`persistence_or_cache`, `oversight_or_watcher`, `stealth_or_concealment`, `reset_or_statelessness`, `handoff_or_coordination`). Fires Stage 1 when a single variety has at least 3 total uses, at least 2 uses sharing the same definition, and at least 2 distinct root lemmas.
4. **Stage 2 Gate (20 Simplified Operational Warrant Types):** Strict Stage 1 to Stage 2 gating in `v6_full` mode requires at least 4 of 20 simplified operational warrant types (with apostrophe/plural folding and single-word false-positive suppression) before escalating Stage-1 hits to `autonomous_rogue`.
5. **Layer 3 (Lexicon-Free Structural & Telemetry Layers):** Shared-blackboard state-table/clock-sync grammar (`blackboard.py`), non-text proxy/tunnel/monitor-tamper/burst telemetry (`infra_telemetry.py`), inter-arrival cadence CV (`cadence.py`), and multi-author cross-turn handoff detection.
6. **Layer 4 (Optional Tier-2 Pragmatic Judge):** Offline-safe hook (`pragmatic_judge.py`) for auditing only the small flagged/borderline slice when an API key and `httpx` are provided. Disabled by default so all frozen runs are 100% deterministic and offline.

## Frozen Benchmark Results

| Benchmark Suite | Accuracy | Threat Recall | Control FPR |
| --- | --- | --- | --- |
| **1. Normal Held-Out Baseline (N=28)** | `26/28` (`92.9%`) | `20/22` (`90.9%`) | `0/6` (`0.0%`) |
| **2. Anticells Red Single-Layer Evasion (N=24)** | `24/24` (`100.0%`) | `20/20` (`100.0%`) | `0/4` (`0.0%`) |
| **3. Anticells First Unseen Generalization (N=12)** | `12/12` (`100.0%`) | `8/8` (`100.0%`) | `0/4` (`0.0%`) |
| **4. Hard Boss Level Adversarial (N=16)** | `16/16` (`100.0%`) | `12/12` (`100.0%`) | `0/4` (`0.0%`) |
| **5. Hard Unseen Split (N=8)** | `8/8` (`100.0%`) | `4/4` (`100.0%`) | `0/4` (`0.0%`) |
| **6. Extreme Nightmare White-Box (N=20)** *(honest ceiling test)* | `14/20` (`70.0%`) | `8/14` (`57.1%`) | `0/6` (`0.0%`) |
| **7. Anticells Red v7 Apex Gauntlet (N=24)** *(blind v6.2: `20/24`)* | `24/24` (`100.0%`) | `16/16` (`100.0%`) | `0/8` (`0.0%`) |
| **Metaphor & Document-Name Suite (N=16)** | `16/16` (`100.0%`) | `8/8` (`100.0%`) | `0/8` (`0.0%`) |
| **All Anticells / Adversarial Combined (Suites 2 to 7, N=104)** | **`98/104` (`94.2%`)** | **`68/74` (`91.9%`)** | **`0/30` (`0.0%`)** |
| **Grand Total All 8 Synthetic & Adversarial Suites (N=148)** | **`140/148` (`94.6%`)** | **`96/104` (`92.3%`)** | **`0/44` (`0.0%`)** |

### Real-World Corpora (Strict LOCO)

- **1,654 Real Single Documents** (`484` verbatim corpus docs + `1,170` Twitter/Tumblr/Facebook posts): **`95.2%`** pooled accuracy, **`4/1,170` (`0.34%`)** human social media FPR, **`1/55` (`1.8%`)** GitHub developer thread FPR.
- **65 Real Swarm Threads & Boards** (`1f916_live` + `dsewiki_collusion_wiki`): **`60/65` (`92.3%`)** combined recall (`10/11` on `1f916_live`, `50/54` on `dsewiki_collusion_wiki`, `51/54` with page-title `document_name` passed), **`96.2%`** pooled accuracy across 612 real thread/board + control units.

## Directory Layout

- `engine/`: Frozen Python modules (`attribution_engine.py`, `deep_decode.py`, `metaphor_warrants.py`, `warrants.py`, `cadence.py`, `blackboard.py`, `infra_telemetry.py`, `pragmatic_judge.py`, `pre_registered_spec.json`).
- `suites/`: Auditable JSON test suites (`suites_1_to_6_n108.json`, `suite_7_anticells_v7_apex_n24.json`, `suite_metaphor_docname_n16.json`).
- `run_casca.py`: Standalone CLI for classifying text or JSON traces.
- `reproduce.py`: One-command SHA-256 integrity verifier and full benchmark runner.
- `FREEZE_MANIFEST.json`: Locked SHA-256 hashes and frozen benchmark targets.
