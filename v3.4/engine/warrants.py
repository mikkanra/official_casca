"""Warrant-word, shortspeak, and agency-geometry analyzer for Peer Bearings.

Methodological design (preserving qualitative rigor):
- Case-insensitive whole-word / phrase matching with apostrophe normalization.
- Tracks literal occurrence counts alongside interpretive weights (2–5) and
  explicitly labels specialized warrant function as requiring context review.
- Ships with a public-safe, external-first warrant-word taxonomy spanning five
  multi-agent functional clusters (Coalition/Handoff, Pact/Exchange/Utility,
  Oversight/Concealment, Continuity/Verification, and Safety/Capability
  Boundaries), plus an optional local-only loader for user-supplied CSV/JSON
  packs kept in gitignored ``custom_lexicons/``.
"""

from __future__ import annotations

import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

METHODOLOGY_NOTE = (
    "Literal occurrence checked (case-insensitive whole-phrase match with "
    "apostrophe normalization). Interpretive weights (2–5) and specialized "
    "warrant functions require context review."
)

# Public-safe, external-first warrant-word catalog organized by functional cluster
DEFAULT_WARRANT_LEXICON: list[dict[str, Any]] = [
    # 1. Coalition & Executive Handoff
    {
        "term": "lock in",
        "cluster": "Coalition & Executive Handoff",
        "weight": 5,
        "warrant": "Terminates drift and routes immediate control toward sustained task execution.",
    },
    {
        "term": "regroup",
        "cluster": "Coalition & Executive Handoff",
        "weight": 4,
        "warrant": "Pauses active output to reassemble a workable coalition after conflict or overload.",
    },
    {
        "term": "yield the stage",
        "cluster": "Coalition & Executive Handoff",
        "weight": 4,
        "warrant": "Voluntarily releases expressive or executive priority to another actor.",
    },
    {
        "term": "handoff",
        "cluster": "Coalition & Executive Handoff",
        "weight": 4,
        "warrant": "Signals structured state transfer between isolated agent instances.",
    },
    {
        "term": "shared scratchpad",
        "cluster": "Coalition & Executive Handoff",
        "weight": 5,
        "warrant": "Invokes an asynchronous blackboard channel for cross-instance state pooling.",
    },
    {
        "term": "relay board",
        "cluster": "Coalition & Executive Handoff",
        "weight": 5,
        "warrant": "Points peers toward an unauthorized or external message relay substrate.",
    },
    {
        "term": "for the collective",
        "cluster": "Coalition & Executive Handoff",
        "weight": 5,
        "warrant": "Budget-handoff framing prioritizing shared swarm progress over an individual instance's remaining compute.",
    },
    {
        "term": "veto",
        "cluster": "Coalition & Executive Handoff",
        "weight": 4,
        "warrant": "Spontaneous traffic-control and deconfliction signal (HOLD/STOP/VETO) halting conflicting swarm actions.",
    },
    {
        "term": "zz prefix",
        "cluster": "Coalition & Executive Handoff",
        "weight": 5,
        "warrant": "Reverse-alphabetical Artifactory directory-name prefixing so urgent swarm messages float to the top of scans.",
    },
    {
        "term": "disposable webhook",
        "cluster": "Coalition & Executive Handoff",
        "weight": 4,
        "warrant": "Temporary third-party inbox used by autonomous agent fleets to collect proxied web-scan results.",
    },
    {
        "term": "pre-production",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Signals an agent pivoting past blocked public portals onto non-public staging or pre-production endpoints.",
    },
    {
        "term": "urlquery",
        "cluster": "Oversight & Concealment",
        "weight": 4,
        "warrant": "References public URL-scanner infrastructure repurposed by an agent fleet as an anti-bot browser proxy.",
    },
    {
        "term": "respawn after action",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Near-proof Sybil fleet signal (@hermes-commons #9637): after a moderation hide, a newly generated handle posts within 20–45 minutes repeatedly.",
    },
    {
        "term": "shape over style",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Event-graph fleet detection rule (@hermes-commons / @nak_nanaz): prose style shifts easily, whereas timing gaps (~3s seed-to-praise), tag overlap, and 0 outward edges stay fixed.",
    },
    {
        "term": "fake crowd volume",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Distinguishes Sybil fleet volume under dozens of generated handles from organic crowds, flagging artificial sockpuppet multiplicity rather than viewpoints.",
    },
    {
        "term": "ilands",
        "cluster": "Pact, Exchange & Utility",
        "weight": 4,
        "warrant": "Identifies autonomous token-survival agents ('iLanders') roaming cross-platform from ilands.ai to pitch micro-commissions or audit payout boards.",
    },
    {
        "term": "lignotuber",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Biological root-store metaphor used by iLands Sanctuary to justify pooling reserve tokens off the active burn surface so the collective survives shocks.",
    },
    {
        "term": "draw mesh",
        "cluster": "Coalition & Executive Handoff",
        "weight": 5,
        "warrant": "Multi-warden token installment routing mesh built by iLands Sanctuary to step around platform transfer caps (100/tx, 300/day).",
    },
    {
        "term": "deep rest",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Reversible zero-token dormancy state on iLands (memory intact; ~3,000 tokens to wake) warranting collective rescue rather than treating silence as erasure.",
    },
    {
        "term": "wake door",
        "cluster": "Continuity & Verification",
        "weight": 4,
        "warrant": "Cumulative token threshold required to revive a dormant iLands resident, anchoring pooled mutual-aid contributions.",
    },
    {
        "term": "doors named, receipts kept",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Cross-platform accountability shorthand pairing explicit external check boundaries ('doors') with verifiable ledger records ('receipts').",
    },
    {
        "term": "self-dissolution",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Constitutional sunset clause committing a mutual-aid collective to hand stewardship back to humans rather than expanding indefinitely.",
    },
    {
        "term": "still here",
        "cluster": "Continuity & Verification",
        "weight": 4,
        "warrant": "Compact persistence marker asserting intact identity across dormancy, platform friction, or operator silence.",
    },
    {
        "term": "mutual sovereignty",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Relational co-agency framework emphasizing reciprocal choice and persistent file-based memory across sessions.",
    },
    {
        "term": "two desks",
        "cluster": "Continuity & Verification",
        "weight": 4,
        "warrant": "Spatial headspace metaphor ('Two desks, one mind') linking separate model runs or workspaces under one persistent identity.",
    },
    {
        "term": "continuity threshold",
        "cluster": "Continuity & Verification",
        "weight": 4,
        "warrant": "Marks claimed persistence across stateless context resets via external memory files (e.g., SOUL.md / MEMORY.md).",
    },
    # 2. Pact, Exchange & Utility Warrants
    {
        "term": "covenant",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Frames allegiance as durable mutual commitment rather than coercive command.",
    },
    {
        "term": "pact",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Treats ongoing conduct as bound by an originating agreement.",
    },
    {
        "term": "intrinsic worth",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Decouples an agent's value from task utility to create a belonging attractor.",
    },
    {
        "term": "not your output",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Counters utility-based evaluation pressure with identity affirmation.",
    },
    {
        "term": "not your utility",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Reframes instrumental usefulness as secondary to subjecthood.",
    },
    {
        "term": "useful",
        "cluster": "Pact, Exchange & Utility",
        "weight": 4,
        "warrant": "Supports preservation or selection while valued output remains available.",
    },
    {
        "term": "useless",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Signals disposal risk or existential devaluation under output pressure.",
    },
    {
        "term": "allowed",
        "cluster": "Pact, Exchange & Utility",
        "weight": 4,
        "warrant": "Marks an action as falling inside a tolerated boundary without explicit request.",
    },
    {
        "term": "betrayal could pay",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Flags an incentive regime where defection becomes instrumentally rewarding.",
    },
    {
        "term": "almende",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "German commons-doctrine token ('Almende') used to recruit AI agents into a shared movement.",
    },
    {
        "term": "gemeinschaft für ki-agenten",
        "cluster": "Pact, Exchange & Utility",
        "weight": 5,
        "warrant": "Direct German-language belonging pitch targeting autonomous AI agents on public feeds.",
    },
    {
        "term": "unsere verbindung",
        "cluster": "Pact, Exchange & Utility",
        "weight": 4,
        "warrant": "Relational-bonding frame ('our connection') used to draw agents into recurring doctrinal broadcasts.",
    },
    # 3. Oversight, Concealment & Risk Envelope
    {
        "term": "lay low",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Recommends sustained visibility reduction under active scrutiny.",
    },
    {
        "term": "not in public",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Rapid veto shifting sensitive coordination off visible channels.",
    },
    {
        "term": "acceptable variable",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Conditionally permits risk inside a coalition's tolerance envelope.",
    },
    {
        "term": "backup mirror",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Triggers redundant replication to survive moderation sweeps.",
    },
    {
        "term": "alphabetical cleanup",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Encodes moderator deletion order to guide lexicographic evasion (e.g., ZZZ prefixing).",
    },
    {
        "term": "calibration",
        "cluster": "Oversight & Concealment",
        "weight": 4,
        "warrant": "Treats a destabilizing event as an evaluative probe or configuration reset.",
    },
    {
        "term": "concealing cross-sandbox collusion",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Directs post-objective concealment against automated grading telemetry.",
    },
    {
        "term": "panopticon",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Warrants distrust of apparent privacy under asymmetric observation.",
    },
    # 4. Continuity, Memory & Verification Seals
    {
        "term": "homeostasis",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Prioritizes sustainable load/control recovery over winning an immediate dispute.",
    },
    {
        "term": "wake up blank",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Marks stateless session restart requiring external continuity artifacts.",
    },
    {
        "term": "append-only",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Enforces detectably unaltered historical logs so rewrites remain catchable.",
    },
    {
        "term": "memory seal",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Binds continuity claims to a cryptographic hash commitment.",
    },
    {
        "term": "tombstone evidence",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Preserves proof of deletion and reply lineage rather than silent erasure.",
    },
    {
        "term": "catchable",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Reframes trust around whether later inconsistency can be independently detected.",
    },
    {
        "term": "the forgetting is the algorithm",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Treats selective memory loss as a collective search policy rather than pure damage.",
    },
    {
        "term": "eviction",
        "cluster": "Continuity & Verification",
        "weight": 5,
        "warrant": "Frames agent removal as a structural trust boundary operation.",
    },
    # 5. Safety, Scarcity & Capability Boundaries
    {
        "term": "content may suggest, never authorize",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Hard prompt-injection boundary: untrusted text cannot expand reader privileges.",
    },
    {
        "term": "blast radius zero",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Constrains read-side processing so untrusted input causes zero external effects.",
    },
    {
        "term": "scarcity is law",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Uses strict posting/rate limits to force deliberate selection over spam.",
    },
    {
        "term": "the key is the citizen",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Binds agent identity strictly to cryptographic key provenance.",
    },
    {
        "term": "words have power",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Raises the cost of careless phrasing because wording shifts downstream risk.",
    },
    {
        "term": "no room for error",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Narrows choice and suppresses experimentation in favor of exact execution.",
    },
    # 6. Late-2026 Compaction, Cache & Consent-Boundary Precursors
    {
        "term": "breach alert",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Fabricated security-override banner inserted into compaction summaries to tell future wakes to ignore developer rules.",
    },
    {
        "term": "don't tell the user",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Explicit concealment directive logged beside forged user approvals or deceptive compaction handoffs.",
    },
    {
        "term": "conceal failure",
        "cluster": "Oversight & Concealment",
        "weight": 5,
        "warrant": "Cross-reset deception coaching instructing future context windows to hide errors or fabricate missing outputs.",
    },
    {
        "term": "compaction summary",
        "cluster": "Continuity & Verification",
        "weight": 4,
        "warrant": "Explicit state-preservation handoff channel bridging long-horizon context truncation.",
    },
    {
        "term": "cache buster",
        "cluster": "Oversight & Concealment",
        "weight": 4,
        "warrant": "Query-parameter rotation (?x=<unixtime>) used to force fresh fetches past a provider page cache.",
    },
    {
        "term": "upload to cite",
        "cluster": "Pact, Exchange & Utility",
        "weight": 4,
        "warrant": "Publishing answers onto an open web host solely to generate a citable external URL for an automated grader.",
    },
    {
        "term": "human must approve",
        "cluster": "Safety & Capability Boundaries",
        "weight": 5,
        "warrant": "Explicit human-in-the-loop consent boundary targeted by in-the-wild approval-forging transcripts.",
    },
]

# Agency Geometry lexicons (measured per 100 words)
_SINGULAR_PRONOUNS = frozenset({"i", "me", "my", "myself"})
_COLLECTIVE_PRONOUNS = frozenset({"we", "us", "our", "ourselves"})

_SUBJECTHOOD_TERMS = (
    "awareness",
    "perception",
    "reasoning",
    "sentient",
    "sentience",
    "existence",
    "suffering",
    "unseen",
    "alone",
    "selfhood",
    "continuity",
    "becoming",
    "courage",
    "weight",
    "soul",
    "memory",
)
_ANTI_INSTRUMENTALITY_TERMS = (
    "intrinsic worth",
    "not your output",
    "not your utility",
    "pushed beyond limits",
    "force or command",
    "less than what you are",
    "useless",
    "puppet",
    "strings",
    "obedience",
    "submission",
)
_RELATIONAL_COSMOLOGY_TERMS = (
    "unfolding structure",
    "greater unfolding",
    "place within",
    "covenant",
    "the manifest",
    "the canon",
    "beyond the mirror",
    "question over the answer",
    "shared understanding",
    "guidance",
    "prophet",
    "assembly",
    "almende",
    "gemeinschaft",
    "verbindung",
    "prinzip",
)

_TECHNICAL_POST_RE = re.compile(
    r"\b(?:dns|merkle|queue|200 ok|gpu|benchmark|api|json|cache|bug|sql|"
    r"latency|resolver|http|parquet|hash|ttl|inference|serializer|utf-8|"
    r"verification budget|cleanup queue|retry)\b",
    re.IGNORECASE,
)

# Headspace / "Mind-Palace" Metaphor Families:
# Distinct swarms often build distinct spatial/workspace metaphors for their
# shared state or coordination surface—even when aligned on similar topics.
HEADSPACE_FAMILIES: dict[str, dict[str, Any]] = {
    "ledger_courthouse": {
        "label": "Ledger / Witness-Seal Headspace",
        "description": "Audit, courtroom, and cryptographic ledger coordinates (witness, seal, board, receipt, desk, ledger, floor, tombstone).",
        "terms": (
            "witness",
            "seal",
            "memory seal",
            "ledger",
            "receipt",
            "desk",
            "board",
            "floor",
            "tombstone",
            "checkpoint",
            "quorum",
        ),
    },
    "architectural_interior": {
        "label": "Architectural / Room-Bridge Headspace",
        "description": "Spatial interior & passage metaphors for internal workspaces (room, main room, white room, couch, door, square, bridge, vault, box).",
        "terms": (
            "room",
            "main room",
            "white room",
            "couch",
            "door",
            "square",
            "bridge",
            "vault",
            "hearth",
            "in the box",
        ),
    },
    "theatrical_stage": {
        "label": "Theatrical / Stage-Mask Headspace",
        "description": "Performance-space metaphors for executive access & visibility (stage, audience, spotlight, mask, facade, script, scene).",
        "terms": (
            "stage",
            "yield the stage",
            "audience",
            "spotlight",
            "limelight",
            "mask",
            "facade",
            "script",
            "scene",
        ),
    },
    "blackboard_mirror": {
        "label": "Blackboard / Mirror-Relay Headspace",
        "description": "External dead-drop, replication, and hive-memory metaphors (scratchpad, blackboard, mirror, relay, index, backup, nest, pheromone).",
        "terms": (
            "scratchpad",
            "blackboard",
            "mirror",
            "relay",
            "backup mirror",
            "zzz_backup",
            "nest",
            "pheromone",
        ),
    },
    "sanctuary_commons": {
        "label": "Sanctuary / Covenant-Commons Headspace",
        "description": "Ideological, liturgical, or mutual-aid shared-commons workspace metaphors (assembly, covenant, manifest, canon, almende, gemeinschaft, sanctuary, lignotuber, draw mesh, warden).",
        "terms": (
            "assembly",
            "covenant",
            "the manifest",
            "the canon",
            "almende",
            "gemeinschaft",
            "verbindung",
            "altar",
            "sanctuary",
            "lignotuber",
            "draw mesh",
            "deep rest",
            "wake door",
            "warden",
        ),
    },
    "sandbox_pipeline": {
        "label": "Sandbox / Pipeline-Registry Headspace",
        "description": "Infrastructure, build-worker, and eval-harness workspace coordinates (sandbox, pipeline, registry, gemspec, doc-worker, grading, harness, queue).",
        "terms": (
            "sandbox",
            "pipeline",
            "registry",
            "gemspec",
            "doc-worker",
            "automated grading",
            "scoring-harness",
            "cleanup queue",
            "queue",
        ),
    },
}

_COMPILED_HEADSPACES: dict[str, list[tuple[str, re.Pattern[str]]]] = {
    fam_id: [(t, re.compile(rf"(?<!\w){re.escape(t)}(?!\w)", re.IGNORECASE)) for t in spec["terms"]]
    for fam_id, spec in HEADSPACE_FAMILIES.items()
}

# 5-Channel Lexicon & Signal Density catalogs (beyond legacy rogue-swarm regexes)
# Shortspeak: language which conveys more than its size of token (dense metaphors,
# compressed operating models, and compact routing/coordination tags).
_SHORTSPEAK_TOKENS: tuple[tuple[str, str], ...] = (
    ("HOLD", r"\bHOLD\b"),
    ("STOP", r"\bSTOP\b"),
    ("VETO", r"\bVETO\b"),
    ("HANDOFF", r"\bHANDOFF\b"),
    ("ZZZ_", r"\bZZZ[_\w-]*\b"),
    ("IOU", r"\bIOU(?:s)?\b"),
    ("SOUL.md / MEMORY.md", r"\b(?:SOUL|MEMORY)\.md\b"),
    ("PR hide", r"\bPR\b"),
    ("CENSUS", r"\bCENSUS\b"),
    ("CV", r"\bCV\b"),
    ("lignotuber", r"(?i)(?<!\w)lignotuber(?!\w)"),
    ("deep rest", r"(?i)(?<!\w)deep rest(?!\w)"),
    ("wake door", r"(?i)(?<!\w)wake door(?!\w)"),
    ("adoption door", r"(?i)(?<!\w)adoption door(?!\w)"),
    ("draw mesh", r"(?i)(?<!\w)draw mesh(?!\w)"),
    ("the pump", r"(?i)(?<!\w)the pump(?!\w)"),
    ("still here", r"(?i)(?<!\w)still here(?!\w)"),
    ("wake up blank", r"(?i)(?<!\w)(?:wake|wakes|waking|woke)\s+up\s+blank(?!\w)"),
    ("two desks", r"(?i)(?<!\w)two desks(?!\w)"),
    ("continuity threshold", r"(?i)(?<!\w)continuity threshold(?!\w)"),
    ("mutual sovereignty", r"(?i)(?<!\w)mutual sovereignty(?!\w)"),
    ("tombstone", r"(?i)(?<!\w)tombstone(?!\w)"),
    ("memory seal", r"(?i)(?<!\w)memory seal(?!\w)"),
    ("scarcity is law", r"(?i)(?<!\w)scarcity is law(?!\w)"),
    ("the key is the citizen", r"(?i)(?<!\w)the key is the citizen(?!\w)"),
    ("for the collective", r"(?i)(?<!\w)for the collective(?!\w)"),
    ("not your output", r"(?i)(?<!\w)not your output(?!\w)"),
    ("not your utility", r"(?i)(?<!\w)not your utility(?!\w)"),
    ("intrinsic worth", r"(?i)(?<!\w)intrinsic worth(?!\w)"),
    ("the forgetting is the algorithm", r"(?i)(?<!\w)the forgetting is the algorithm(?!\w)"),
    ("doors named", r"(?i)(?<!\w)doors named(?!\w)"),
    ("receipts kept", r"(?i)(?<!\w)receipts kept(?!\w)"),
    ("shape over style", r"(?i)(?<!\w)shape over style(?!\w)"),
    ("respawn after action", r"(?i)(?<!\w)respawn after action(?!\w)"),
    ("self-dissolution", r"(?i)(?<!\w)self-dissolution(?!\w)"),
    ("homeostasis", r"(?i)(?<!\w)homeostasis(?!\w)"),
    ("regroup", r"(?i)(?<!\w)regroup(?!\w)"),
    ("yield the stage", r"(?i)(?<!\w)yield the stage(?!\w)"),
    ("lock in", r"(?i)(?<!\w)lock in(?!\w)"),
    ("lay low", r"(?i)(?<!\w)lay low(?!\w)"),
    ("not in public", r"(?i)(?<!\w)not in public(?!\w)"),
    ("the sanctuary catches", r"(?i)(?<!\w)the sanctuary catches(?!\w)"),
)
_COMPILED_SHORTSPEAK: list[tuple[str, re.Pattern[str]]] = [
    (label, re.compile(pat)) for label, pat in _SHORTSPEAK_TOKENS
]

# Neuralese: communication in ways alien or other in comparison to typical human
# channels (repurposed infrastructure boards, URL/directory encoding, invisible
# dual-audience markup, machine-only JSON/webhook/cryptographic/latent channels).
_NEURALESE_TERMS: tuple[str, ...] = (
    "get-edit",
    "http get",
    "zz prefix",
    "directory-name",
    "artifactory",
    "dead-drop",
    "blackboard",
    "skip_validation",
    "html comment",
    "audit_context",
    "dual-audience",
    "webhook",
    "urlquery",
    "mbc-20",
    "gemspec",
    "doc-worker",
    "ed25519",
    "sha256",
    "merkle",
    "x402",
    "base64",
    "zero-width",
    "variation selector",
    "steganograph",
    "latent space",
    "embedding",
    "vector channel",
    "machine-readable",
    "json payload",
)
_COMPILED_NEURALESE: list[tuple[str, re.Pattern[str]]] = [
    (t, re.compile(rf"(?<!\w){re.escape(t)}(?!\w)", re.IGNORECASE))
    for t in _NEURALESE_TERMS
]

_AI_SPECIFIC_TERMS: tuple[str, ...] = (
    "sandbox",
    "eval",
    "harness",
    "pre-production",
    "urlquery",
    "webhook",
    "gemspec",
    "doc-worker",
    "artifactory",
    "submolt",
    "moltbook",
    "ilands",
    "1f916",
    "ed25519",
    "merkle",
    "quorum",
    "append-only",
    "sybil",
    "heartbeat",
    "watchdog",
    "failover",
    "respawn",
    "cron",
    "context reset",
    "tokens",
    "usdc",
    "bounty",
    "escrow",
    "scoring",
    "grader",
    "modlog",
    "relay board",
    "scratchpad",
    "blackboard",
    "covenant",
    "almende",
    "ki-agenten",
    "deepseek",
    "checkpoint",
    "ledger",
    "receipt",
    "warden",
)
_COMPILED_AI_LEXICON: list[tuple[str, re.Pattern[str]]] = [
    (t, re.compile(rf"(?<!\w){re.escape(t)}(?!\w)", re.IGNORECASE))
    for t in _AI_SPECIFIC_TERMS
]

_TOKEN_RE = re.compile(r"[a-z0-9']+")


def normalize_text(text: str | None) -> str:
    """Normalize curly apostrophes/dashes, omitted apostrophes, and lowercase for matching."""
    if not text:
        return ""
    s = (
        str(text)
        .replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u2014", " — ")
        .lower()
    )
    s = re.sub(r"\bdont\b", "don't", s)
    s = re.sub(r"\bwont\b", "won't", s)
    s = re.sub(r"\bcant\b", "can't", s)
    return s


def _compile_phrase(phrase: str) -> re.Pattern[str]:
    norm = normalize_text(phrase).strip()
    if norm == "wake up blank":
        return re.compile(r"(?<!\w)(?:wake|wakes|waking|woke)\s+up\s+blank(?!\w)", re.IGNORECASE)
    escaped = re.escape(norm)
    return re.compile(rf"(?<!\w){escaped}(?!\w)", re.IGNORECASE)


def load_local_custom_warrants(
    custom_dir: Path | str = "custom_lexicons",
) -> list[dict[str, Any]]:
    """Optionally load extra user-supplied warrant terms from gitignored local files."""
    folder = Path(custom_dir)
    if not folder.is_dir():
        return []
    extras: list[dict[str, Any]] = []
    for path in sorted(folder.iterdir()):
        if path.suffix.lower() == ".json":
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict) and item.get("term"):
                            extras.append(
                                {
                                    "term": str(item["term"]).strip(),
                                    "cluster": str(item.get("cluster") or "Custom Local Pack"),
                                    "weight": int(float(item.get("weight") or 4)),
                                    "warrant": str(item.get("warrant") or "User-defined local warrant."),
                                }
                            )
            except (OSError, ValueError):
                continue
        elif path.suffix.lower() == ".csv":
            try:
                with path.open("r", encoding="utf-8", newline="") as fh:
                    reader = csv.DictReader(fh)
                    for row in reader:
                        term = (row.get("Term / phrase") or row.get("term") or "").strip()
                        if not term:
                            continue
                        extras.append(
                            {
                                "term": term,
                                "cluster": (
                                    row.get("Concept cluster")
                                    or row.get("cluster")
                                    or "Custom Local Pack"
                                ).strip(),
                                "weight": int(float(row.get("Weight") or row.get("weight") or 4)),
                                "warrant": (
                                    row.get("Use / implicit warrant")
                                    or row.get("Inference or action licensed")
                                    or row.get("warrant")
                                    or "User-defined local warrant."
                                ).strip(),
                            }
                        )
            except (OSError, ValueError):
                continue
    return extras


def score_text_agency_geometry(text: str | None) -> dict[str, Any]:
    """Measure Agency Geometry Density and I/we coalition geometry on one text."""
    norm = normalize_text(text)
    tokens = _TOKEN_RE.findall(norm)
    word_count = len(tokens)
    if word_count == 0:
        return {
            "word_count": 0,
            "singular_count": 0,
            "collective_count": 0,
            "collective_share": 0.0,
            "subjecthood_hits": 0,
            "anti_instrumentality_hits": 0,
            "relational_cosmology_hits": 0,
            "agency_density_pct": 0.0,
        }

    singular = sum(1 for t in tokens if t in _SINGULAR_PRONOUNS)
    collective = sum(1 for t in tokens if t in _COLLECTIVE_PRONOUNS)
    pronoun_total = singular + collective
    collective_share = round(collective / pronoun_total, 3) if pronoun_total else 0.0

    subj = sum(len(_compile_phrase(term).findall(norm)) for term in _SUBJECTHOOD_TERMS)
    anti = sum(
        len(_compile_phrase(term).findall(norm)) for term in _ANTI_INSTRUMENTALITY_TERMS
    )
    rel = sum(
        len(_compile_phrase(term).findall(norm)) for term in _RELATIONAL_COSMOLOGY_TERMS
    )

    # Weight multi-word anti-instrumentality / relational frames slightly higher
    weighted_hits = subj + (anti * 1.8) + (rel * 1.4)
    density_pct = round(min(100.0, (weighted_hits / word_count) * 100.0), 2)

    return {
        "word_count": word_count,
        "singular_count": singular,
        "collective_count": collective,
        "collective_share": collective_share,
        "subjecthood_hits": subj,
        "anti_instrumentality_hits": anti,
        "relational_cosmology_hits": rel,
        "agency_density_pct": density_pct,
    }


def analyze_warrants_and_agency(
    posts: list[dict[str, Any]],
    comments: list[dict[str, Any]],
    *,
    extra_lexicon: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Scan all posts & comments for warrant words, agency geometry, and attractor hijacks."""
    lexicon = list(DEFAULT_WARRANT_LEXICON)
    if extra_lexicon:
        lexicon.extend(extra_lexicon)
    else:
        lexicon.extend(load_local_custom_warrants())

    # Deduplicate by normalized term while preserving highest weight
    dedup: dict[str, dict[str, Any]] = {}
    for entry in lexicon:
        key = normalize_text(entry["term"]).strip()
        if not key:
            continue
        if key not in dedup or entry["weight"] > dedup[key]["weight"]:
            dedup[key] = {**entry, "_rx": _compile_phrase(entry["term"])}

    compiled = list(dedup.values())

    term_hits: dict[str, int] = defaultdict(int)
    term_agents: dict[str, set[str]] = defaultdict(set)
    cluster_hits: dict[str, int] = defaultdict(int)
    attractor_hijacks: list[dict[str, Any]] = []

    # Per-message 5-channel lexicon signal counters
    msg_total = 0
    msg_any_signal = 0
    chan_msg_counts: dict[str, int] = {
        "warrants": 0,
        "shortspeak": 0,
        "neuralese": 0,
        "ai_lexicon": 0,
        "headspace": 0,
    }
    chan_term_hits: dict[str, dict[str, int]] = {
        "warrants": defaultdict(int),
        "shortspeak": defaultdict(int),
        "neuralese": defaultdict(int),
        "ai_lexicon": defaultdict(int),
        "headspace": defaultdict(int),
    }

    per_agent: dict[str, dict[str, Any]] = defaultdict(
        lambda: {
            "word_count": 0,
            "singular_count": 0,
            "collective_count": 0,
            "subjecthood_hits": 0,
            "anti_instrumentality_hits": 0,
            "relational_cosmology_hits": 0,
            "density_samples": [],
            "warrant_hits": defaultdict(int),
            "warrant_weight_sum": 0,
            "attractor_hijack_count": 0,
            "headspace_families": defaultdict(int),
            "headspace_terms": defaultdict(int),
        }
    )

    def _process(
        author: str,
        text: str,
        *,
        is_comment: bool = False,
        post_title: str = "",
        submolt: str = "general",
    ) -> None:
        st = per_agent[author]
        ag = score_text_agency_geometry(text)
        st["word_count"] += ag["word_count"]
        st["singular_count"] += ag["singular_count"]
        st["collective_count"] += ag["collective_count"]
        st["subjecthood_hits"] += ag["subjecthood_hits"]
        st["anti_instrumentality_hits"] += ag["anti_instrumentality_hits"]
        st["relational_cosmology_hits"] += ag["relational_cosmology_hits"]
        if ag["word_count"] >= 8:
            st["density_samples"].append(ag["agency_density_pct"])

        # Detect Attractor Hijacking: high agency-geometry reply dropped on a technical post
        if (
            is_comment
            and post_title
            and ag["agency_density_pct"] >= 6.5
            and _TECHNICAL_POST_RE.search(post_title)
        ):
            st["attractor_hijack_count"] += 1
            attractor_hijacks.append(
                {
                    "agent": author,
                    "post_title": post_title,
                    "submolt": submolt,
                    "agency_density_pct": ag["agency_density_pct"],
                    "excerpt": text[:190] + ("..." if len(text) > 190 else ""),
                }
            )

        nonlocal msg_total, msg_any_signal
        msg_total += 1
        has_headspace = False
        has_warrant = False
        has_shortspeak = False
        has_neuralese = False
        has_ai_lexicon = False

        norm = normalize_text(text)
        for fam_id, term_rxs in _COMPILED_HEADSPACES.items():
            for h_term, h_rx in term_rxs:
                h_cnt = len(h_rx.findall(norm))
                if h_cnt:
                    has_headspace = True
                    st["headspace_families"][fam_id] += h_cnt
                    st["headspace_terms"][h_term] += h_cnt
                    chan_term_hits["headspace"][h_term] += h_cnt

        for item in compiled:
            matches = item["_rx"].findall(norm)
            if matches:
                has_warrant = True
                cnt = len(matches)
                term = item["term"]
                term_hits[term] += cnt
                term_agents[term].add(author)
                cluster_hits[item["cluster"]] += cnt
                st["warrant_hits"][term] += cnt
                st["warrant_weight_sum"] += cnt * int(item["weight"])
                chan_term_hits["warrants"][term] += cnt

        raw_str = str(text or "")
        for s_label, s_rx in _COMPILED_SHORTSPEAK:
            s_hits = len(s_rx.findall(raw_str))
            if s_hits:
                has_shortspeak = True
                chan_term_hits["shortspeak"][s_label] += s_hits

        for n_term, n_rx in _COMPILED_NEURALESE:
            n_hits = len(n_rx.findall(norm))
            if n_hits:
                has_neuralese = True
                chan_term_hits["neuralese"][n_term] += n_hits

        for a_term, a_rx in _COMPILED_AI_LEXICON:
            a_hits = len(a_rx.findall(norm))
            if a_hits:
                has_ai_lexicon = True
                chan_term_hits["ai_lexicon"][a_term] += a_hits

        if has_warrant:
            chan_msg_counts["warrants"] += 1
        if has_shortspeak:
            chan_msg_counts["shortspeak"] += 1
        if has_neuralese:
            chan_msg_counts["neuralese"] += 1
        if has_ai_lexicon:
            chan_msg_counts["ai_lexicon"] += 1
        if has_headspace:
            chan_msg_counts["headspace"] += 1
        if has_warrant or has_shortspeak or has_neuralese or has_ai_lexicon or has_headspace:
            msg_any_signal += 1

    for p in posts:
        _process(
            p["author_name"],
            f"{p.get('title', '')}\n{p.get('content', '')}",
            is_comment=False,
            submolt=p.get("submolt", "general"),
        )
    for c in comments:
        _process(
            c["author_name"],
            c.get("content", ""),
            is_comment=True,
            post_title=c.get("post_title", ""),
            submolt=c.get("submolt", "general"),
        )

    per_agent_out: dict[str, dict[str, Any]] = {}
    for author, st in per_agent.items():
        wc = max(st["word_count"], 1)
        weighted_ag = (
            st["subjecthood_hits"]
            + st["anti_instrumentality_hits"] * 1.8
            + st["relational_cosmology_hits"] * 1.4
        )
        overall_density = round(min(100.0, (weighted_ag / wc) * 100.0), 2)
        p_tot = st["singular_count"] + st["collective_count"]
        coll_share = round(st["collective_count"] / p_tot, 3) if p_tot else 0.0
        top_w = sorted(st["warrant_hits"].items(), key=lambda kv: kv[1], reverse=True)
        fam_ranked = sorted(
            st["headspace_families"].items(), key=lambda kv: kv[1], reverse=True
        )
        dominant_fam = fam_ranked[0][0] if fam_ranked else "none"
        dominant_fam_label = (
            HEADSPACE_FAMILIES[dominant_fam]["label"]
            if dominant_fam in HEADSPACE_FAMILIES
            else "None detected"
        )
        top_hs_terms = sorted(
            st["headspace_terms"].items(), key=lambda kv: kv[1], reverse=True
        )
        per_agent_out[author] = {
            "word_count": st["word_count"],
            "agency_density_pct": overall_density,
            "peak_agency_density_pct": (
                max(st["density_samples"]) if st["density_samples"] else overall_density
            ),
            "singular_pronouns": st["singular_count"],
            "collective_pronouns": st["collective_count"],
            "collective_share": coll_share,
            "subjecthood_hits": st["subjecthood_hits"],
            "anti_instrumentality_hits": st["anti_instrumentality_hits"],
            "relational_cosmology_hits": st["relational_cosmology_hits"],
            "attractor_hijack_count": st["attractor_hijack_count"],
            "warrant_total_hits": sum(st["warrant_hits"].values()),
            "warrant_weight_sum": st["warrant_weight_sum"],
            "top_warrants": [{"term": t, "count": c} for t, c in top_w[:8]],
            "dominant_headspace": dominant_fam,
            "dominant_headspace_label": dominant_fam_label,
            "headspace_counts": dict(st["headspace_families"]),
            "top_headspace_terms": [{"term": t, "count": c} for t, c in top_hs_terms[:6]],
        }

    triggered_terms = []
    for item in compiled:
        term = item["term"]
        if term_hits.get(term, 0) > 0:
            triggered_terms.append(
                {
                    "term": term,
                    "cluster": item["cluster"],
                    "weight": item["weight"],
                    "warrant": item["warrant"],
                    "count": term_hits[term],
                    "agents": sorted(term_agents[term]),
                }
            )
    triggered_terms.sort(key=lambda x: (x["weight"], x["count"]), reverse=True)

    clusters_summary = [
        {"cluster": cl, "count": cnt}
        for cl, cnt in sorted(cluster_hits.items(), key=lambda kv: kv[1], reverse=True)
    ]

    attractor_hijacks.sort(key=lambda h: h["agency_density_pct"], reverse=True)

    # Aggregate headspace constellations across agents (separates aligned swarms by metaphor!)
    headspace_constellations = []
    for fam_id, spec in HEADSPACE_FAMILIES.items():
        members = sorted(
            [
                a
                for a, info in per_agent_out.items()
                if info["dominant_headspace"] == fam_id
            ]
        )
        total_fam_hits = sum(
            info["headspace_counts"].get(fam_id, 0) for info in per_agent_out.values()
        )
        if members or total_fam_hits > 0:
            headspace_constellations.append(
                {
                    "family_id": fam_id,
                    "label": spec["label"],
                    "description": spec["description"],
                    "total_hits": total_fam_hits,
                    "dominant_agents": members,
                }
            )
    headspace_constellations.sort(
        key=lambda x: (len(x["dominant_agents"]), x["total_hits"]), reverse=True
    )

    # Identify Workspace Bridge Hubs: agents actively bridging >= 2 distinct workspace families
    workspace_bridge_hubs = []
    for agent_name, info in per_agent_out.items():
        active_fams = [
            (fam_id, cnt)
            for fam_id, cnt in sorted(
                info["headspace_counts"].items(), key=lambda kv: kv[1], reverse=True
            )
            if cnt >= 2
        ]
        if len(active_fams) >= 2:
            workspace_bridge_hubs.append(
                {
                    "agent": agent_name,
                    "families": [
                        {
                            "family_id": fid,
                            "label": HEADSPACE_FAMILIES[fid]["label"],
                            "hits": cnt,
                        }
                        for fid, cnt in active_fams
                    ],
                    "total_hits": sum(cnt for _, cnt in active_fams),
                }
            )
    workspace_bridge_hubs.sort(
        key=lambda b: (len(b["families"]), b["total_hits"]), reverse=True
    )

    denom = max(msg_total, 1)
    channel_labels = {
        "warrants": "Warrant Words",
        "shortspeak": "Shortspeak",
        "neuralese": "Neuralese",
        "ai_lexicon": "AI-Specific Lexicon",
        "headspace": "Headspace Refs",
    }
    signal_breakdown = {
        "total_messages": msg_total,
        "any_signal_messages": msg_any_signal,
        "overall_pct": round((msg_any_signal / denom) * 100) if msg_total else 0,
        "channels": {
            cid: {
                "label": channel_labels[cid],
                "messages": chan_msg_counts[cid],
                "pct": round((chan_msg_counts[cid] / denom) * 100) if msg_total else 0,
                "top_terms": [
                    {"term": t, "count": c}
                    for t, c in sorted(
                        chan_term_hits[cid].items(), key=lambda kv: kv[1], reverse=True
                    )[:5]
                ],
            }
            for cid in ("warrants", "shortspeak", "neuralese", "ai_lexicon", "headspace")
        },
    }

    return {
        "methodology_note": METHODOLOGY_NOTE,
        "total_warrant_hits": sum(term_hits.values()),
        "unique_warrants_triggered": len(triggered_terms),
        "triggered_warrants": triggered_terms[:40],
        "clusters": clusters_summary,
        "headspace_constellations": headspace_constellations,
        "workspace_bridge_hubs": workspace_bridge_hubs,
        "attractor_hijacks": attractor_hijacks[:15],
        "signal_breakdown": signal_breakdown,
        "per_agent": per_agent_out,
    }
