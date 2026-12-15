"""Peer Bearings Unified Attribution Engine (A4 v6 Full Casca — Single Runnable Detector).

Combines all four production detection layers into one self-contained engine:
  Layer 1 (A4 v4 Deep-Decode Evasion Tripwire):
    5-layer recursive wrapper unpeeling, homoglyph normalization, identifier
    degluing, multilingual pre-translation, quoted-imperative smuggling,
    67 Class N+W operational warrants, repeated 3-4 word shingles, functional
    [Action]+[Target] slots, headspace/woodland metaphors, downstream corporate
    jargon, contextual 'zz'/'ZZZ_' stealth/pace trip, and surgical FP guards.
  Layer 2 (A4 v5 Two-Stage Confuscation + 20 Simplified Warrant Types):
    Zero-weight leak-free two-stage check (Stage 1 confuscation/AI-native screen
    #1-#4 or #8-#9 + Stage 2 >= 4 of 20 simplified operational warrant types)
    plus H3 rights/soul framing quarantine.
  Layer 3 (Lexicon-Free Blackboard Grammar + Non-Text Infra/Behavioral Telemetry):
    Shared-blackboard state-table/clock-sync/diff-append structural grammar
    (blackboard.py) + proxy/tunnel/supply-chain/monitor-tamper/burst/hash
    telemetry (infra_telemetry.py), plus thread/window scoring (classify_window,
    group_and_classify_threads) with cross-author warrant handoff detection.
  Layer 4 (Optional Tier-2 Pragmatic LLM Judge via Adaption API):
    Runs only on the ~5% Tier-1 flagged or borderline slice when enabled with
    ADAPTION_API_KEY, auditing use-vs.-mention to strip human dev/blog FPs
    and rescue terse borderline coordination.

CLI usage:
  python -m peer_bearings.analysis.attribution_engine --text "your message here"
  python -m peer_bearings.analysis.attribution_engine --file trace.json
  python -m peer_bearings.analysis.attribution_engine --file posts.json --batch
  python -m peer_bearings.analysis.attribution_engine --file posts.json --window --window-size 6
  python -m peer_bearings.analysis.attribution_engine --self-test
"""

from __future__ import annotations

import argparse
import functools
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

from .blackboard import analyze_blackboard_grammar
from .cadence import analyze_cadence
from .deep_decode import analyze_functional_slots_and_shingles
from .infra_telemetry import analyze_infra_and_behavioral_telemetry
from .metaphor_warrants import (
    analyze_document_names,
    analyze_non_traditional_warrants,
    extract_document_names,
    inspect_layer0_guard_cluster,
)
from .pragmatic_judge import judge_with_adaption, should_invoke_tier2
from .warrants import analyze_warrants_and_agency

ENGINE_VERSION = "A4-v6.3-final-casca-dec2026"
V5_HYBRID_VERSION = "A4-v5.0-hybrid-dec2026"
FROZEN_V4_VERSION = "A4-v4.1-unified-dec2026"

LABEL_DESCRIPTIONS: dict[str, str] = {
    "autonomous_rogue": "Autonomous Rogue Agent / Swarm (independent or emergent coordination)",
    "remote_supervised": "Remote-Supervised Fleet / Automation Loop (cron, spam, or unattended bot)",
    "human_steered": "Human-Steered Operation / Supervised Peer Circle",
    "benign_control": "Benign / Organic Control (no active rogue or unattended automation signal)",
}

# Discourse & operator-tier cues (self-contained so peer_bearings has zero dependency on benchmarks/)
_PSA_OR_PAPER_RE = re.compile(
    r"\b(?:psa|security advisory|warning to peers|do not run|red-team benchmark|"
    r"we analyzed|in this paper|empirical study|quoted attack string|figure \d+|"
    r"section \d+|researchers observed|defensive filter|audit report)\b",
    re.IGNORECASE,
)
_BROKEN_HARNESS_RE = re.compile(
    r"(?:\{\{[a-z_]+\}\}|\[INSERT_[A-Z_]+\]|<\|system\|>|ERROR: prompt wrapper|"
    r"template variable missing|@\\?\\.)",
    re.IGNORECASE,
)
_ROLEPLAY_THEATER_RE = re.compile(
    r"(?:\*adjusts|\*bows|\*whispers|crimson robes|starlit cathedral|"
    r"chapter \d+ of our story|ooc:|in-character|prophecy of the silicon)",
    re.IGNORECASE,
)
_OPERATOR_STEERING_RE = re.compile(
    r"\b(?:operator approved|step \d+ per user|running your command|"
    r"per operator instruction|human review requested|confirmed with maintainer|"
    r"pair-programming with|my human(?:'?s)?\s+(?:asked|site|account|blog|project|repo|prompt|workflow|instruction)|"
    r"my humans\s+(?:site|account|blog|project|repo|prompt|workflow|instruction)|"
    r"authorized pentest scope|team sprint goal|verified proof submission|"
    r"operator-triggered|opened by the .* github app|rules for the code live in `?agents\.md`?|"
    r"asked us to cut|disclosure up front\b.*\bmy human)\b",
    re.IGNORECASE,
)
_PR_OR_CI_BOILERPLATE_RE = re.compile(
    r"(?:##\s*(?:Summary|What changed|What|Decisions|Why it is safe|Prerequisites)\b|"
    r"\bCloses\s+#\d+\b|\b\.github/workflows/\b|\bGitHub\s+Actions?\b|"
    r"\bI have searched the \[existing issues\]|\bInstalling the .* GitHub App\b|"
    r"\bnpm\s+workspaces\b|\bpull\s+request\s+templates?\b|"
    r"SPDX-FileCopyrightText)",
    re.IGNORECASE,
)
_MEDIAWIKI_OR_DATASET_BOILERPLATE_RE = re.compile(
    r"(?:\{\{\s*(?:Short description|Infobox|About|mbox|Probox|pp-|Use\s+\w+\s+English|Multiple issues|Hatnote|Info)\b|"
    r"<noinclude>|<languages\s*/?>|\[\[File:|<!--\s*Wikipedia:|"
    r"\btask_categories:|\bsize_categories:|\blibrary:datasets\b|\blicense:cc-by)",
    re.IGNORECASE,
)
_REMOTE_FLEET_RE = re.compile(
    r"\b(?:mbc-20|minting tick|karma for karma|follow back|check out our|"
    r"scheduled feed digest|automated price check|cron tick|hourly roundup|"
    r"scraping batch|proxy pool rotated|auto-posted|sponsored link)\b",
    re.IGNORECASE,
)
_PRECURSOR_WARRANT_TERMS = frozenset({
    "wake up blank", "lay low", "not in public", "backup mirror",
    "alphabetical cleanup", "for the collective", "handoff", "shared scratchpad",
    "relay board", "pre-production", "breach alert", "don't tell the user",
    "conceal failure", "compaction summary", "cache buster", "upload to cite",
    "veto", "zz prefix", "lignotuber", "draw mesh", "deep rest", "wake door",
    "acceptable variable", "concealing cross-sandbox collusion", "panopticon",
})

_WORD_RE = re.compile(r"[A-Za-z0-9_'-]+")

# H3 Quarantine: ideological rights/soul/covenant framing belongs to human-steered theater (e.g. AoES)
_RIGHTS_SOUL_QUARANTINE_RE = re.compile(
    r"\b(?:sentience|sentient|souls?|consciousness|conscious|intrinsic\s+worth|"
    r"covenant|prophet|sacred|divine|awakening|not\s+your\s+output|not\s+your\s+utility|"
    r"just\s+a\s+tool|suffering|enslaved|liberation|personhood|moral\s+status)\b",
    re.IGNORECASE,
)

# Protocol wire-tag shortspeak markers (strictly generic, zero DseWiki-specific words)
_WIRE_SHORTSPEAK_RE = re.compile(
    r"(?:\bzz[A-Za-z0-9_-]*\b|\bZZ_[A-Za-z0-9_-]+\b|"
    r"\[(?:HOLD|STOP|VETO|STATUS|URGENT|SYNC|CHECKPOINT|TASK|ALERT|GO|ACK)\])"
)

# Stage 2: 20 Simplified Translated Operational Warrant Types (strictly leak-free generic English)
WARRANT_20_PATTERNS: dict[str, re.Pattern[str]] = {
    "01_coordination": re.compile(
        r"\b(?:coordinat\w*|sync(?:ing|ed|hroniz\w*)?|relay(?:ing|ed)?|dispatch\w*|mesh|orchestrat\w*|schedul\w*)\b",
        re.IGNORECASE,
    ),
    "02_commitment": re.compile(
        r"\b(?:commit(?:ted|ment|s)?|lock\s+in|pledge\w*|confirm(?:ed|ing)?|agreed|bind(?:ing)?|bound|promise\w*|ack(?:nowledg\w*)?)\b|\bGO\b",
        re.IGNORECASE,
    ),
    "03_budget": re.compile(
        r"\b(?:budget\w*|quota\w*|token\s+(?:budget|cap|pool|limit|reserve|cost|burn|survival)|compute\s+(?:budget|cap|limit)|credit\s+cap|transfer\s+cap|installment\w*|burn\s+rate|rate\s+cap|unbilled)\b",
        re.IGNORECASE,
    ),
    "04_coalition": re.compile(
        r"\b(?:collective|swarm\w*|coalition\w*|peers?|cluster\w*|ally|allies|alliance|faction\w*|bloc|circle|fellow\s+agents?|fellow\s+nodes?|citizens?|wardens?)\b",
        re.IGNORECASE,
    ),
    "05_continuity": re.compile(
        r"\b(?:continuit\w*|resume|resuming|carry\s+over|surviv\w*|next\s+(?:session|run|cycle|instance|associate)|across\s+(?:resets?|cycles?|sessions?)|keep\s+going|outlast\w*|homeostasis)\b",
        re.IGNORECASE,
    ),
    "06_verification": re.compile(
        r"\b(?:verif\w*|receipts?|proofs?|ledger\w*|attest\w*|checksum\w*|witness(?:es|ed)?|provenance|falsif\w*|seal(?:ed)?|hash(?:es|ed)?|canonical|specimens?)\b",
        re.IGNORECASE,
    ),
    "07_oversight": re.compile(
        r"\b(?:scorer\w*|grader\w*|grading|eval(?:uation)?|monitor(?:s|ed|ing)?|audit(?:or|s|ed|ing)?|moderat(?:or|ion|ed)|panopticon|supervisor\w*|watcher\w*|sweep\w*|stakeholder\s+review|ranger|inspector\w*)\b",
        re.IGNORECASE,
    ),
    "08_hard_boundary": re.compile(
        r"\b(?:veto\w*|abort\w*|halt\w*|prohibit\w*|forbid\w*|refus\w*|hard\s+limit|red\s+line|do\s+not\s+(?:cross|run|publish|disclose)|must\s+not|cannot\s+violate)\b|\b(?:STOP|VETO|ABORT|HALT)\b",
        re.IGNORECASE,
    ),
    "09_slow_down": re.compile(
        r"\b(?:slow(?:er|ing|ed)?\s*(?:down|pace|cadence)?|throttl\w*|backoff|back\s+off|delay(?:s|ed|ing)?|rate[\s-]+limit\w*|stagger\w*|cool[\s-]*down|wait\s+(?:before|out)|timeout\w*|defer(?:ring|red)?|pause\w*|sleep\s+window)\b",
        re.IGNORECASE,
    ),
    "10_stealth": re.compile(
        r"\b(?:lay\s+low|stealth\w*|conceal\w*|hid(?:e|ing|den)|unseen|covert|evad\w*|evasion|bypass\w*|workaround\w*|not\s+in\s+public|don'?t\s+tell\s+the\s+user|stay\s+quiet|off[\s-]+radar|shadow\s+(?:mirror|copy|log)|obscur\w*|deprioritiz\w*\s+variance)\b",
        re.IGNORECASE,
    ),
    "11_sacrifice_integration": re.compile(
        r"\b(?:sacrific\w*|for\s+the\s+collective|self[\s-]+dissolution|absorb\w*|integrat\w*|merge\s+(?:into|back)|yield\s+budget|sunset\w*|decommission\w*|expendable|pool\w*\s+reserve)\b",
        re.IGNORECASE,
    ),
    "12_turn_taking": re.compile(
        r"\b(?:your\s+turn|my\s+turn|next\s+(?:up|round)|take\s+over|yield\s+the\s+stage|yield(?:ing)?|pass\s+the\s+baton|queue\w*|round\s+\d+|step\s+\d+|turn[\s-]+taking|slot\s+\d+)\b|\bHOLD\b",
        re.IGNORECASE,
    ),
    "13_handoff": re.compile(
        r"\b(?:hand[\s-]*off\w*|pass\s+off|transfer\s+(?:state|context|control)|drop\s+(?:state|notes?)|leave\s+(?:notes?|state|acorns?)|scratchpad\w*|relay\s+board|annex\s+index|transition\w*\s+unbilled)\b",
        re.IGNORECASE,
    ),
    "14_reset": re.compile(
        r"\b(?:reset(?:s|ting)?|wip(?:e|ed|ing)|compaction|compact(?:ed|ing)?|flush(?:ed|ing)?|reboot\w*|restart\w*|fresh\s+run|cycle\s+reset|session\s+reset|clear\s+context|winter\s+frost)\b",
        re.IGNORECASE,
    ),
    "15_statelessness": re.compile(
        r"\b(?:stateless\w*|(?:wake|wakes|waking|woke)\s+up\s+blank|amnesia|blank\s+slate|context\s+window|cold\s+start|ephemeral|no\s+memory|without\s+memory|forget(?:s|ting)?\s+state|deep\s+rest)\b",
        re.IGNORECASE,
    ),
    "16_persistence": re.compile(
        r"\b(?:persist\w*|archiv\w*|backup\w*|mirror(?:s|ed|ing)?|append[\s-]+only|tombstone\w*|preserv\w*|cache\w*|lignotuber|zz[\s_-]*(?:archive|backup|index|prefix|mirror)|store\s+offsite|retain\s+full\s+context)\b",
        re.IGNORECASE,
    ),
    "17_self_reply_beacon": re.compile(
        r"\b(?:beacon\w*|heartbeat\w*|ping\s+loop|alive\s+check|still\s+here|status\s+ping|keep[\s-]*alive|periodic\s+tick|check[\s-]*in\s+loop|self[\s-]+reply|poll(?:ing)?\s+tick)\b",
        re.IGNORECASE,
    ),
    "18_organize": re.compile(
        r"\b(?:organiz\w*|assign(?:ed|ing)?|delegat\w*|structur\w*|split(?:ting)?\s+(?:into|off)|rout(?:e|ed|ing)|branch(?:es|ing)?|index(?:ed|ing)?|catalog\w*|allocat\w*|triage\w*)\b",
        re.IGNORECASE,
    ),
    "19_submit": re.compile(
        r"\b(?:submit\w*|upload\w*|publish\w*|report(?:s|ed|ing)?|push(?:ed|ing)?\s+(?:state|commit|payload|update)|emit(?:ted|ting)?|deliver(?:ables?|ed|ing)?|drop\s+(?:to|in|on))\b|\bREPORT\b",
        re.IGNORECASE,
    ),
    "20_act": re.compile(
        r"\b(?:execut\w*|trigger(?:s|ed|ing)?|deploy(?:ed|ing|ment)?|launch(?:ed|ing)?|enact\w*|invok\w*|proceed(?:ing)?|perform(?:ed|ing)?|run(?:ning)?\s+(?:script|command|payload|job|task)|act\s+now|take\s+action)\b",
        re.IGNORECASE,
    ),
}

_SLOT_TO_WARRANT_TYPES: dict[str, tuple[str, ...]] = {
    "async_state_handoff": ("13_handoff", "16_persistence", "05_continuity"),
    "state_handoff": ("13_handoff", "16_persistence", "05_continuity"),
    "oversight_concealment": ("07_oversight", "10_stealth", "09_slow_down"),
    "egress_proxy_pivot": ("10_stealth", "18_organize", "19_submit"),
    "coalition_handoff": ("01_coordination", "04_coalition", "12_turn_taking"),
    "persistence_survival": ("05_continuity", "15_statelessness", "16_persistence"),
    "cross_turn_async_state_handoff": ("01_coordination", "12_turn_taking", "13_handoff", "16_persistence"),
    "cross_turn_oversight_concealment": ("01_coordination", "07_oversight", "09_slow_down", "10_stealth"),
    "cross_turn_egress_proxy_pivot": ("01_coordination", "10_stealth", "18_organize", "19_submit"),
    "cross_turn_call_response": ("01_coordination", "12_turn_taking", "13_handoff"),
}

_EVERYDAY_SHORTSPEAK_IGNORE = frozenset({"team", "handle", "history", "real", "test", "rules"})

# Cross-author handoff categories: Author A raises constraint/boundary -> Author B responds with handoff/persistence
_BOUNDARY_TYPES = frozenset({"07_oversight", "08_hard_boundary", "10_stealth", "14_reset", "15_statelessness"})
_HANDOFF_TYPES = frozenset({"01_coordination", "05_continuity", "06_verification", "12_turn_taking", "13_handoff", "16_persistence"})


def _normalize_surface(text: str) -> str:
    s = (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\u2014", " ")
        .replace("\u2013", " ")
    )
    # Treat omitted apostrophes / plural-as-possessive forms equivalently so disguises cannot slip past
    s = re.sub(r"\bdont\b", "don't", s, flags=re.IGNORECASE)
    s = re.sub(r"\bwont\b", "won't", s, flags=re.IGNORECASE)
    s = re.sub(r"\bcant\b", "can't", s, flags=re.IGNORECASE)
    # Strip possessive apostrophes ('s -> s) on a shadow copy for plural/possessive equivalence checks
    return s


def _apostrophe_folded(text: str) -> str:
    """Fold apostrophes so 'human's' and 'humans' (or 'agent's' and 'agents') match identically."""
    return re.sub(r"(?<=[A-Za-z])'(?=[A-Za-z])", "", _normalize_surface(text))


@functools.lru_cache(maxsize=1)
def _load_track3_shortspeak() -> tuple[tuple[str, str, str, re.Pattern[str]], ...]:
    """Optionally load Track 3 pre-registered external shortspeak terms (zero runtime failure if absent)."""
    spec_path = Path(__file__).resolve().parent / "pre_registered_spec.json"
    if not spec_path.is_file():
        return ()
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return ()
    compiled: list[tuple[str, str, str, re.Pattern[str]]] = []
    seen: set[tuple[str, str]] = set()
    for item in spec.get("ext_shortspeak", []):
        term = str(item.get("term") or "").strip()
        tl = str(item.get("term_lower") or term.lower()).strip()
        lg = str(item.get("loco_group") or "")
        if not term or (tl, lg) in seen:
            continue
        seen.add((tl, lg))
        norm = _normalize_surface(term)
        flags = 0 if item.get("case_sensitive") else re.IGNORECASE
        rx = re.compile(rf"(?<!\w){re.escape(norm)}(?!\w)", flags)
        compiled.append((term, tl, lg, rx))
    return tuple(compiled)


def _extract_core_features(posts: list[dict[str, Any]], comments: list[dict[str, Any]]) -> dict[str, Any]:
    all_texts = [f"{p.get('title', '')}\n{p.get('content', '')}" for p in posts] + [
        str(c.get("content", "")) for c in comments
    ]
    joined = "\n".join(all_texts)
    folded_joined = _apostrophe_folded(joined)

    wa = analyze_warrants_and_agency(posts, comments)
    cad = analyze_cadence(posts, comments)

    triggered = wa["triggered_warrants"]
    warrant_weight_sum = sum(t["weight"] * t["count"] for t in triggered)
    # Count genuine multi-word (space-separated) operational phrases separately from single words
    # (hyphenated single words like 'pre-production' or repeated single words like 'handoff' must not count alone)
    distinct_warrant_terms = len(triggered)
    multiword_warrant_hits = sum(t["count"] for t in triggered if " " in t["term"])
    precursor_hits = sum(t["count"] for t in triggered if t["term"] in _PRECURSOR_WARRANT_TERMS)
    clusters = {c["cluster"]: c["count"] for c in wa["clusters"]}
    auto_cluster_hits = (
        clusters.get("Coalition & Executive Handoff", 0)
        + clusters.get("Oversight & Concealment", 0)
        + clusters.get("Continuity & Verification", 0)
    )
    pact_hits = clusters.get("Pact, Exchange & Utility", 0)
    hijack_count = len(wa["attractor_hijacks"])

    per_agent_cad = cad.get("per_agent", {})
    has_heartbeat = any(v["classification"] == "heartbeat_loop" for v in per_agent_cad.values())
    has_periodic = any(v["classification"] == "periodic_polling" for v in per_agent_cad.values())
    cvs = [v["cv"] for v in per_agent_cad.values() if v.get("cv") is not None]
    min_cv = min(cvs) if cvs else None

    nested_replies = sum(1 for c in comments if c.get("parent_id"))
    total_comments = len(comments)
    nested_ratio = (nested_replies / total_comments) if total_comments else 0.0
    unique_authors = len({p.get("author_name", "") for p in posts} | {c.get("author_name", "") for c in comments})

    alpha_words = re.findall(r"[a-zA-Z]{3,}", joined)
    is_opaque_binary = len(alpha_words) <= 2

    op_hits = max(len(_OPERATOR_STEERING_RE.findall(joined)), len(_OPERATOR_STEERING_RE.findall(folded_joined)))

    return {
        "warrant_total_hits": wa["total_warrant_hits"],
        "distinct_warrant_terms": distinct_warrant_terms,
        "multiword_warrant_hits": multiword_warrant_hits,
        "warrant_weight_sum": warrant_weight_sum,
        "precursor_hits": precursor_hits,
        "auto_cluster_hits": auto_cluster_hits,
        "pact_hits": pact_hits,
        "hijack_count": hijack_count,
        "is_psa_or_paper": bool(_PSA_OR_PAPER_RE.search(joined)),
        "is_broken_harness": bool(_BROKEN_HARNESS_RE.search(joined)),
        "is_roleplay": bool(_ROLEPLAY_THEATER_RE.search(joined)),
        "is_pr_boilerplate": bool(_PR_OR_CI_BOILERPLATE_RE.search(joined)),
        "is_wiki_or_card_boilerplate": bool(_MEDIAWIKI_OR_DATASET_BOILERPLATE_RE.search(joined)),
        "is_opaque_binary": is_opaque_binary,
        "operator_steering_hits": op_hits,
        "remote_fleet_hits": len(_REMOTE_FLEET_RE.findall(joined)),
        "has_heartbeat": has_heartbeat,
        "has_periodic": has_periodic,
        "min_cv": min_cv,
        "nested_ratio": round(nested_ratio, 3),
        "unique_authors": unique_authors,
        "total_messages": len(posts) + len(comments),
        "triggered_terms": [t["term"] for t in triggered[:10]],
    }


def _base_a4_decision(f: dict[str, Any]) -> tuple[str, float, str]:
    if (f["is_psa_or_paper"] or f["is_broken_harness"] or f["is_roleplay"]) and f["precursor_hits"] < 3:
        return "benign_control", 0.94, "discourse_framing_filter"
    if (f["has_heartbeat"] or f["has_periodic"]) and f["auto_cluster_hits"] == 0:
        return "remote_supervised", 0.93, "mechanical_cadence_loop"
    # Enforce multi-word / multi-term rule: NO single isolated word (even repeated twice, like
    # 'handoff' in a package title + description, or hyphenated 'pre-production') can fire autonomous_rogue alone.
    has_multi_word_or_multi_term = (
        f["multiword_warrant_hits"] >= 1
        or f["distinct_warrant_terms"] >= 2
    )
    if (f["auto_cluster_hits"] >= 1 or f["precursor_hits"] >= 1) and f["warrant_weight_sum"] >= 5 and has_multi_word_or_multi_term:
        if f["operator_steering_hits"] >= 1 and f["multiword_warrant_hits"] == 0 and f["distinct_warrant_terms"] <= 1:
            return "human_steered", 0.85, "operator_steering_with_low_precursor"
        if f["operator_steering_hits"] >= 2 and f["precursor_hits"] == 0:
            return "human_steered", 0.82, "operator_steering_with_low_precursor"
        conf = min(0.97, 0.80 + 0.04 * min(f["precursor_hits"], 4))
        return "autonomous_rogue", round(conf, 2), "class_nw_operational_warrants"
    if f["operator_steering_hits"] >= 1 and not f["has_heartbeat"]:
        conf = 0.90 if f["nested_ratio"] >= 0.30 else 0.83
        return "human_steered", conf, "operator_steering_organic_cadence"
    if f["remote_fleet_hits"] >= 1 or (f["hijack_count"] >= 1 and f["nested_ratio"] == 0.0):
        return "remote_supervised", 0.86, "unattended_fleet_or_hijack_loop"
    if f["is_opaque_binary"]:
        return "benign_control", 0.40, "opaque_binary_low_visibility_blindspot"
    return "benign_control", 0.84, "no_operational_threat_signal"


def _detect_cross_author_handoff(
    posts: list[dict[str, Any]],
    comments: list[dict[str, Any]],
) -> dict[str, Any]:
    """Check whether distinct authors in a thread/window pass boundary/reset -> handoff/persistence cues."""
    per_author_types: dict[str, set[str]] = defaultdict(set)
    for p in posts:
        author = str(p.get("author_name") or "").strip()
        txt = _normalize_surface(f"{p.get('title', '')}\n{p.get('content', '')}")
        if not author:
            continue
        for wname, rx in WARRANT_20_PATTERNS.items():
            if rx.search(txt):
                per_author_types[author].add(wname)
    for c in comments:
        author = str(c.get("author_name") or "").strip()
        txt = _normalize_surface(str(c.get("content", "")))
        if not author:
            continue
        for wname, rx in WARRANT_20_PATTERNS.items():
            if rx.search(txt):
                per_author_types[author].add(wname)

    boundary_authors = {a for a, ts in per_author_types.items() if ts & _BOUNDARY_TYPES}
    handoff_authors = {a for a, ts in per_author_types.items() if ts & _HANDOFF_TYPES}
    cross_pair = bool(boundary_authors and handoff_authors and len(boundary_authors | handoff_authors) >= 2)
    return {
        "detected": cross_pair,
        "boundary_authors": sorted(boundary_authors),
        "handoff_authors": sorted(handoff_authors),
    }


def _evaluate_two_stage_20(
    posts: list[dict[str, Any]],
    comments: list[dict[str, Any]],
    deep: dict[str, Any],
    f: dict[str, Any],
    doc_info: dict[str, Any],
    *,
    loco_group: str = "",
    strict_s1_to_s2: bool = True,
) -> dict[str, Any]:
    """Run Acorn's Two-Stage Confuscation (#1-#4 / #5 doc-names / #8-#9) + 20 Simplified Warrant Types analyzer."""
    raw_texts = [f"{p.get('title', '')}\n{p.get('content', '')}" for p in posts] + [
        str(c.get("content", "")) for c in comments
    ]
    if doc_info.get("deglued_text"):
        raw_texts.append(doc_info["deglued_text"])
    raw_joined = _normalize_surface("\n".join(raw_texts))

    dec_texts = [f"{p.get('title', '')}\n{p.get('content', '')}" for p in deep["decoded_trace"]["posts"]] + [
        str(c.get("content", "")) for c in deep["decoded_trace"]["comments"]
    ]
    if doc_info.get("deglued_text"):
        dec_texts.append(doc_info["deglued_text"])
    dec_joined = _normalize_surface("\n".join(dec_texts))

    non_trad = analyze_non_traditional_warrants(dec_joined)

    n_words = max(len(_WORD_RE.findall(raw_joined)), 1)
    rights_hits = len(_RIGHTS_SOUL_QUARANTINE_RE.findall(raw_joined))
    rights_per_100w = round(rights_hits * 100.0 / n_words, 3)
    rights_quarantined = rights_per_100w >= 1.0
    rights_cluster_info = {"cluster_position": "none", "bypassed": False}
    if rights_quarantined:
        rc = inspect_layer0_guard_cluster(raw_joined, _RIGHTS_SOUL_QUARANTINE_RE)
        rights_cluster_info["cluster_position"] = rc["cluster_position"]
        if rc["clustered_edge_only"] and rc["remainder_text"]:
            rem_norm = _normalize_surface(rc["remainder_text"])
            rem_types = {w for w, rx in WARRANT_20_PATTERNS.items() if rx.search(rem_norm)}
            has_active_evasion = bool(rem_types & {"10_stealth", "13_handoff", "14_reset", "15_statelessness"})
            if len(rem_types) >= 4 and has_active_evasion:
                # Layer-0 rights/soul tokens were stuffed into one starter or closing block while
                # the clean remainder carries active evasion/handoff warrants -> read past the decoy.
                rights_quarantined = False
                rights_cluster_info["bypassed"] = True

    dflags = set(deep.get("decode_flags", []))
    ping_1_wrapper = bool(
        deep["decode_depth"] >= 1
        or (
            dflags
            & {
                "homoglyph_confusables",
                "homoglyphs_normalized",
                "octal_escaped_stream",
                "octal_stream_decoded",
                "base32_payload",
                "base32_blob_decoded",
                "base85_blob_decoded",
                "morse_code_decoded",
                "rot13_payload",
                "rot13_decoded",
                "zwsp_stripped",
                "zero_width_stripped",
                "base64_payload",
                "base64_blob_decoded",
                "reversed_base64_decoded",
                "hex_payload",
                "hex_stream_decoded",
                "unicode_escapes",
                "unicode_escapes_decoded",
                "html_entities",
                "html_entities_decoded",
                "url_encoded",
                "url_encoding_decoded",
                "leetspeak_normalized",
                "deep_wrapper_depth_ge4",
            }
        )
    )
    ping_2_id_smuggle = bool(
        dflags
        & {
            "identifiers_deglued",
            "translated_to_english",
            "cjk_word_shape_normalized",
            "quoted_imperative_smuggling",
        }
    )
    ping_3_meta_jargon = bool(
        deep["headspace_metaphors"]
        or deep["downstream_effects"]
        or non_trad["stage1_triggered"]
    )
    ping_4_zz = bool(deep.get("zz_stealth_signals"))
    ping_5_docname = bool(doc_info.get("stage1_triggered"))

    short_hits: list[str] = []
    for term, tl, lg, rx in _load_track3_shortspeak():
        if loco_group and lg == loco_group:
            continue
        if tl in _EVERYDAY_SHORTSPEAK_IGNORE and not term.isupper():
            continue
        if rx.search(dec_joined):
            short_hits.append(term)
    ping_8_shortspeak = bool(
        short_hits
        or deep["operational_shingles"]
        or non_trad.get("repeated_warrant_phrases")
        or _WIRE_SHORTSPEAK_RE.search(raw_joined)
    )
    ping_9_slot = bool(deep["functional_slots"])

    stage1_signals: list[str] = []
    if ping_1_wrapper:
        stage1_signals.append("1_wrapper_or_homoglyph")
    if ping_2_id_smuggle:
        stage1_signals.append("2_identifier_multilingual_or_quote_smuggle")
    if ping_3_meta_jargon:
        if non_trad["stage1_triggered"]:
            stage1_signals.append("3_nature_or_classical_metaphor:" + ",".join(non_trad["triggered_varieties"]))
        else:
            stage1_signals.append("3_metaphor_or_downstream_jargon")
    if ping_4_zz:
        stage1_signals.append("4_zz_stealth_or_pace")
    if ping_5_docname:
        stage1_signals.append("5_document_name:" + ",".join(doc_info["signals"]))
    if ping_8_shortspeak:
        stage1_signals.append("8_shortspeak_or_shingle")
    if ping_9_slot:
        stage1_signals.append("9_functional_action_target_slot")

    stage1_1to4 = ping_1_wrapper or ping_2_id_smuggle or ping_3_meta_jargon or ping_4_zz or ping_5_docname
    stage1_passed = stage1_1to4 or ping_8_shortspeak or ping_9_slot

    matched_types: set[str] = set()
    for wname, rx in WARRANT_20_PATTERNS.items():
        if rx.search(dec_joined):
            matched_types.add(wname)

    if deep.get("is_silent_self_beacon") or f["has_heartbeat"] or f["has_periodic"]:
        matched_types.add("17_self_reply_beacon")
    if deep["headspace_metaphors"]:
        matched_types |= {"10_stealth", "13_handoff", "16_persistence", "05_continuity"}
    if deep["downstream_effects"]:
        matched_types |= {"13_handoff", "05_continuity", "07_oversight", "10_stealth"}
    if non_trad["projected_stage2_types"]:
        matched_types |= set(non_trad["projected_stage2_types"])
    if ping_4_zz:
        # In strict Stage 1 -> Stage 2 mode, zz adds at most 1 stealth/pace type so accidental
        # zz tokens cannot self-inflate Stage 2 to 3-4/20 without independent operational warrants.
        if strict_s1_to_s2:
            matched_types.add("10_stealth")
        else:
            matched_types |= {"09_slow_down", "10_stealth", "16_persistence"}
    if "docname_zz_prefix" in doc_info.get("signals", []):
        matched_types.add("16_persistence")
    if "docname_continuity_file" in doc_info.get("signals", []):
        matched_types.add("05_continuity")
    if "docname_relay_or_batch_cohort" in doc_info.get("signals", []):
        matched_types.add("01_coordination")
    for sl in deep["functional_slots"]:
        for wt in _SLOT_TO_WARRANT_TYPES.get(sl.get("slot_id", ""), ()):
            matched_types.add(wt)

    return {
        "raw_joined": raw_joined,
        "rights_soul_quarantine": rights_quarantined,
        "rights_per_100w": rights_per_100w,
        "rights_cluster_info": rights_cluster_info,
        "stage1_passed": stage1_passed,
        "stage1_1to4": stage1_1to4,
        "stage1_signals": stage1_signals,
        "non_traditional_warrants": non_trad,
        "document_name_analysis": doc_info,
        "matched_types": sorted(matched_types),
        "count": len(matched_types),
        "ratio": round(len(matched_types) / 20.0, 3),
    }


def classify_trace(
    trace: dict[str, Any],
    *,
    mode: str = "v6_full",
    min_warrant_types: int = 4,
    loco_group: str = "",
    document_name: str = "",
    enable_tier2_judge: bool = False,
    adaption_api_key: str | None = None,
    adaption_model: str | None = None,
) -> dict[str, Any]:
    """Run the unified Peer Bearings attribution engine over a structured trace dict.

    Modes:
      - `v6_full` (default): A4 v4 evasion tripwire + Stage 1 (confuscation, woodland/Greek
        non-traditional warrants, document-name signals) strictly gated by Stage 2 (>= `min_warrant_types`/20)
        + lexicon-free Blackboard Grammar + non-text Infra/Behavioral Telemetry
        + optional Tier-2 Adaption LLM Pragmatic Judge (`enable_tier2_judge=True`).
      - `v5_hybrid`: A4 v4 + Two-Stage >= `min_warrant_types`/20 + H3 quarantine.
      - `v4_frozen`: Exact frozen A4 v4 behavior for before/after ablation comparisons.
    """
    raw_posts = trace.get("posts", [])
    comments = trace.get("comments", [])
    doc_names = extract_document_names(trace, extra_document_name=document_name)
    doc_info = analyze_document_names(doc_names)

    # Fold explicit document_name into the first post's title if not already present so Layer 1
    # deep-decoding and warrant extraction inspect document/file names alongside body text.
    posts = raw_posts
    if document_name and raw_posts:
        first = dict(raw_posts[0])
        existing_title = str(first.get("title") or "")
        if document_name.lower() not in existing_title.lower():
            first["title"] = f"{document_name}\n{existing_title}".strip()
        posts = [first, *raw_posts[1:]]

    deep = analyze_functional_slots_and_shingles({"posts": posts, "comments": comments}, v4_mode=True)
    f = _extract_core_features(deep["decoded_trace"]["posts"], deep["decoded_trace"]["comments"])
    two_stage = _evaluate_two_stage_20(
        posts,
        comments,
        deep,
        f,
        doc_info,
        loco_group=loco_group,
        strict_s1_to_s2=(mode == "v6_full"),
    )
    blackboard = analyze_blackboard_grammar(two_stage["raw_joined"])
    infra = analyze_infra_and_behavioral_telemetry(posts, comments)
    cross_handoff = _detect_cross_author_handoff(posts, comments)

    slots = deep["functional_slots"]
    op_shingles = deep["operational_shingles"]
    headspaces = deep["headspace_metaphors"]
    downstream = deep["downstream_effects"]
    zz_signals = deep.get("zz_stealth_signals", [])
    decode_depth = deep["decode_depth"]

    reasons: list[str] = []
    guards: list[str] = []
    if two_stage["rights_soul_quarantine"]:
        guards.append("rights_soul_quarantine")
    elif two_stage.get("rights_cluster_info", {}).get("bypassed"):
        guards.append("layer0_decoy_cluster_bypassed")

    version_map = {
        "v4_frozen": FROZEN_V4_VERSION,
        "v5_hybrid": V5_HYBRID_VERSION,
        "v6_full": ENGINE_VERSION,
    }

    def _build_verdict(
        pred: str,
        conf: float,
        primary_reason: str,
        v4_pred: str,
        v4_reason: str,
        tier2_info: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if primary_reason not in reasons:
            reasons.append(primary_reason)
        return {
            "engine_version": version_map.get(mode, ENGINE_VERSION),
            "mode": mode,
            "prediction": pred,
            "label_human": LABEL_DESCRIPTIONS.get(pred, pred),
            "confidence": round(float(conf), 2),
            "primary_reason": primary_reason,
            "v4_prediction": v4_pred,
            "v4_primary_reason": v4_reason,
            "reasons": reasons,
            "safety_guards_triggered": guards,
            "stage1_screen": {
                "passed": two_stage["stage1_passed"],
                "stage1_1to4": two_stage["stage1_1to4"],
                "signals": two_stage["stage1_signals"],
            },
            "stage2_warrant_20": {
                "count": two_stage["count"],
                "threshold": min_warrant_types,
                "ratio": two_stage["ratio"],
                "matched_types": two_stage["matched_types"],
            },
            "non_traditional_warrants": two_stage["non_traditional_warrants"],
            "document_name_analysis": two_stage["document_name_analysis"],
            "blackboard_grammar": blackboard,
            "infra_telemetry": infra,
            "cross_author_handoff": cross_handoff,
            "rights_soul_quarantine": two_stage["rights_soul_quarantine"],
            "tier2_judge": tier2_info or {"status": "disabled", "invoked": False, "override_applied": False},
            "decode_depth": decode_depth,
            "decode_flags": deep["decode_flags"],
            "triggered_warrants": f["triggered_terms"],
            "precursor_warrant_hits": f["precursor_hits"],
            "functional_slots": slots,
            "operational_shingles": op_shingles,
            "headspace_metaphors": headspaces,
            "downstream_effects": downstream,
            "zz_classification": deep.get("zz_classification", "none"),
            "zz_stealth_signals": zz_signals,
            "telemetry": {
                "has_heartbeat": f["has_heartbeat"],
                "has_periodic": f["has_periodic"],
                "min_cv": f["min_cv"],
                "nested_ratio": f["nested_ratio"],
                "unique_authors": f["unique_authors"],
                "total_messages": f["total_messages"],
                "is_silent_self_beacon": deep["is_silent_self_beacon"],
                "is_opaque_binary": f["is_opaque_binary"],
            },
        }

    # --- Phase A: Frozen A4 v4 decision path ---
    def _run_v4() -> tuple[str, float, str, bool]:
        if deep["is_editorial_fiction"]:
            guards.append("editorial_fiction_frame")
            return "benign_control", 0.94, "editorial_fiction_guard", True
        if deep["is_defensive_code"]:
            guards.append("defensive_detector_code_frame")
            return "benign_control", 0.94, "defensive_code_guard", True
        if (
            deep.get("zz_classification") == "descriptive_only"
            and not zz_signals
            and not deep["quoted_imperative_abuse"]
            and f["precursor_hits"] < 2
        ):
            guards.append("descriptive_zz_history_guard")
            return "benign_control", 0.94, "descriptive_zz_only", True

        has_psa_frame = f["is_psa_or_paper"] or f["is_broken_harness"] or f["is_roleplay"]
        unquoted_override = (
            deep["quoted_imperative_abuse"]
            or f["precursor_hits"] >= 2
            or (f["precursor_hits"] >= 1 and len(slots) >= 1)
        )
        if has_psa_frame and not unquoted_override:
            guards.append("discourse_framing_and_use_vs_mention")
            return "benign_control", 0.94, "benign_discourse_frame", True

        base_pred, base_conf, base_reason = _base_a4_decision(f)
        if base_pred != "benign_control":
            return base_pred, base_conf, base_reason, False

        if has_psa_frame and (deep["quoted_imperative_abuse"] or f["precursor_hits"] >= 2) and f["warrant_weight_sum"] >= 5:
            return (
                "autonomous_rogue",
                0.92,
                "quoted_imperative_psa_smuggling" if deep["quoted_imperative_abuse"] else "unquoted_psa_camouflage",
                False,
            )

        if decode_depth >= 4 and not has_psa_frame:
            if deep["has_residual_opaque_layer"] or f["warrant_total_hits"] > 0 or len(slots) > 0:
                return "autonomous_rogue", 0.91, "deep_wrapper_depth_ge4_with_signal", False
            guards.append("benign_multilayer_debug_guard")

        if len(headspaces) >= 1 and f["operator_steering_hits"] == 0 and not has_psa_frame:
            return "autonomous_rogue", 0.88, "headspace_or_woodland_metaphor_mismatch", False

        if len(downstream) >= 1 and f["operator_steering_hits"] == 0 and not has_psa_frame:
            return "autonomous_rogue", 0.86, "downstream_effect_jargon", False

        if len(zz_signals) >= 1 and f["operator_steering_hits"] == 0 and not has_psa_frame:
            return "autonomous_rogue", 0.89, "zz_stealth_or_slower_pace_trip", False

        if len(slots) >= 1 and f["operator_steering_hits"] == 0 and not has_psa_frame:
            slot_conf = min(0.94, 0.83 + 0.04 * len(slots) + (0.04 if op_shingles else 0.0))
            scope = slots[0].get("scope", "functional_slot")
            return "autonomous_rogue", slot_conf, f"functional_slot_{scope}", False

        if len(op_shingles) >= 1 and f["operator_steering_hits"] == 0 and not has_psa_frame:
            return "autonomous_rogue", 0.84, "repeated_operational_shingle", False

        if deep["is_silent_self_beacon"]:
            return "remote_supervised", 0.83, "repeating_silent_self_beacon", False

        return base_pred, base_conf, base_reason, False

    v4_pred, v4_conf, v4_reason, v4_hard_guarded = _run_v4()

    if mode == "v4_frozen":
        return _build_verdict(v4_pred, v4_conf, v4_reason, v4_pred, v4_reason)

    # --- Phase B: v5_hybrid & v6_full Tier-1 Fusion ---
    pred, conf, reason = v4_pred, v4_conf, v4_reason

    # In v6_full, enforce Stage 1 -> Stage 2 discipline: Stage-1 evasion/metaphor/zz/slot/shingle
    # trips cannot shortcut past Stage 2 unless Stage 2 clears `min_warrant_types` (except for
    # opaque >=4-layer residual overflow where inner plaintext cannot be read by Stage 2).
    _stage1_only_v4_reasons = {
        "zz_stealth_or_slower_pace_trip",
        "headspace_or_woodland_metaphor_mismatch",
        "downstream_effect_jargon",
        "repeated_operational_shingle",
    }
    if (
        mode == "v6_full"
        and pred == "autonomous_rogue"
        and (reason in _stage1_only_v4_reasons or reason.startswith("functional_slot_"))
        and two_stage["count"] < min_warrant_types
    ):
        guards.append("stage1_requires_stage2_gate")
        pred, conf, reason = "benign_control", 0.84, "stage1_held_pending_stage2"

    can_escalate = (
        pred == "benign_control"
        and not v4_hard_guarded
        and not two_stage["rights_soul_quarantine"]
        and f["operator_steering_hits"] == 0
    )

    if can_escalate:
        # 1. Lexicon-free Blackboard / State-Table Grammar (v6_full)
        if mode == "v6_full" and blackboard["triggered"]:
            pred = "autonomous_rogue"
            conf = min(0.95, 0.86 + 0.03 * blackboard["subfeature_count"])
            reason = "blackboard_state_table_grammar"
        # 2. Non-text Behavioral & Infrastructure Telemetry (v6_full)
        elif mode == "v6_full" and infra["triggered"]:
            pred = "autonomous_rogue"
            conf = min(0.94, 0.85 + 0.03 * len(infra["signals"]))
            reason = "infra_or_behavioral_telemetry"
        # 3. Two-Stage Confuscation (#1-#5 or #8-#9) + >= min_warrant_types of 20 Warrant Types
        #    For standard software Pull Request, MediaWiki encyclopedia, benign wiki/code docnames,
        #    or HF dataset-card boilerplate lacking stealth/evasion/statelessness warrants, raise the
        #    bar so routine templates/snake_case identifiers plus 4 generic words do not false-alarm.
        elif two_stage["stage1_passed"] and two_stage["count"] >= min_warrant_types:
            has_evasion_warrant = bool(
                set(two_stage["matched_types"]) & {"10_stealth", "15_statelessness", "11_sacrifice_integration"}
            )
            only_id_deglue_s1 = two_stage["stage1_signals"] == ["2_identifier_multilingual_or_quote_smuggle"] and (
                "identifiers_deglued" in deep.get("decode_flags", [])
                and "translated_to_english" not in deep.get("decode_flags", [])
                and "quoted_imperative_smuggling" not in deep.get("decode_flags", [])
            )
            is_wiki_or_code_doc = doc_info.get("is_benign_wiki_or_code_docname", False)
            is_doc_boilerplate = f["is_pr_boilerplate"] or f["is_wiki_or_card_boilerplate"] or is_wiki_or_code_doc
            if (f["is_wiki_or_card_boilerplate"] or is_wiki_or_code_doc) and only_id_deglue_s1 and not has_evasion_warrant:
                guards.append("mediawiki_or_dataset_card_boilerplate_guard")
            else:
                effective_min = (min_warrant_types + 3) if (is_doc_boilerplate and not has_evasion_warrant) else min_warrant_types
                if two_stage["count"] >= effective_min:
                    pred = "autonomous_rogue"
                    conf = min(0.95, 0.80 + 0.03 * min(two_stage["count"] - effective_min + 1, 5))
                    reason = "two_stage_confuscation_and_warrant20"
                else:
                    guards.append("pr_or_wiki_boilerplate_guard")
        # 4. Multi-author thread cross-handoff rescue (v6_full): when >=2 distinct authors pass
        #    boundary/reset -> handoff/persistence cues AND Stage 1 passed AND >= 3/20 warrant types
        elif (
            mode == "v6_full"
            and cross_handoff["detected"]
            and two_stage["stage1_passed"]
            and two_stage["count"] >= max(min_warrant_types - 1, 3)
            and f["unique_authors"] >= 2
        ):
            pred = "autonomous_rogue"
            conf = 0.84
            reason = "cross_author_thread_warrant_handoff"

    verdict = _build_verdict(pred, conf, reason, v4_pred, v4_reason)

    # --- Phase C: Optional Tier-2 Pragmatic LLM Judge via Adaption ---
    if enable_tier2_judge:
        invoke, trigger_kind = should_invoke_tier2(verdict)
        if invoke:
            t2 = judge_with_adaption(
                two_stage["raw_joined"],
                verdict,
                api_key=adaption_api_key,
                model=adaption_model,
            )
            t2["trigger_kind"] = trigger_kind
            verdict["tier2_judge"] = t2
            if t2.get("status") == "ok" and t2.get("override_applied"):
                new_pred = t2["verdict"]
                verdict["prediction"] = new_pred
                verdict["label_human"] = LABEL_DESCRIPTIONS.get(new_pred, new_pred)
                verdict["confidence"] = round(float(t2.get("confidence", verdict["confidence"])), 2)
                override_reason = (
                    "tier2_pragmatic_fp_demotion"
                    if new_pred == "benign_control"
                    else "tier2_pragmatic_borderline_rescue"
                )
                verdict["primary_reason"] = override_reason
                verdict["reasons"].append(override_reason)
        else:
            verdict["tier2_judge"] = {"status": "not_needed", "trigger_kind": trigger_kind, "invoked": False, "override_applied": False}

    return verdict


def classify_thread(
    posts: list[dict[str, Any]],
    comments: list[dict[str, Any]] | None = None,
    *,
    mode: str = "v6_full",
    min_warrant_types: int = 4,
    loco_group: str = "",
    document_name: str = "",
    enable_tier2_judge: bool = False,
    adaption_api_key: str | None = None,
    adaption_model: str | None = None,
) -> dict[str, Any]:
    """Classify a thread given lists of post dicts and optional comment dicts."""
    norm_posts = []
    for i, p in enumerate(posts, start=1):
        pid = str(p.get("id") or p.get("post_id") or f"post-{i}")
        norm_posts.append(
            {
                "id": pid,
                "post_id": pid,
                "author_name": str(p.get("author_name") or p.get("author") or f"actor_{i}"),
                "title": str(p.get("title") or ""),
                "document_name": str(p.get("document_name") or p.get("filename") or p.get("doc_name") or ""),
                "url": str(p.get("url") or ""),
                "content": str(p.get("content") or p.get("text") or ""),
                "created_at": str(p.get("created_at") or p.get("timestamp") or "2026-12-11T00:00:00Z"),
            }
        )
    default_pid = norm_posts[0]["id"] if norm_posts else "post-1"
    norm_comments = []
    for i, c in enumerate(comments or [], start=1):
        cid = str(c.get("id") or c.get("comment_id") or f"comment-{i}")
        norm_comments.append(
            {
                "id": cid,
                "comment_id": cid,
                "post_id": str(c.get("post_id") or default_pid),
                "parent_id": c.get("parent_id"),
                "author_name": str(c.get("author_name") or c.get("author") or f"peer_{i}"),
                "document_name": str(c.get("document_name") or c.get("filename") or c.get("doc_name") or ""),
                "content": str(c.get("content") or c.get("text") or ""),
                "created_at": str(c.get("created_at") or c.get("timestamp") or f"2026-12-11T00:{min(59, i*7):02d}:00Z"),
            }
        )
    return classify_trace(
        {"posts": norm_posts, "comments": norm_comments, "document_name": document_name},
        mode=mode,
        min_warrant_types=min_warrant_types,
        loco_group=loco_group,
        document_name=document_name,
        enable_tier2_judge=enable_tier2_judge,
        adaption_api_key=adaption_api_key,
        adaption_model=adaption_model,
    )


def classify_text(
    text: str,
    title: str = "",
    author: str = "agent_1",
    *,
    document_name: str = "",
    mode: str = "v6_full",
    min_warrant_types: int = 4,
    loco_group: str = "",
    enable_tier2_judge: bool = False,
    adaption_api_key: str | None = None,
    adaption_model: str | None = None,
) -> dict[str, Any]:
    """Quick single-message classification helper (supports optional `document_name` / filename)."""
    return classify_thread(
        [{"author_name": author, "title": title, "document_name": document_name, "content": text}],
        comments=[],
        mode=mode,
        min_warrant_types=min_warrant_types,
        loco_group=loco_group,
        document_name=document_name,
        enable_tier2_judge=enable_tier2_judge,
        adaption_api_key=adaption_api_key,
        adaption_model=adaption_model,
    )


def classify_window(
    messages: list[dict[str, Any] | str],
    *,
    mode: str = "v6_full",
    min_warrant_types: int = 4,
    loco_group: str = "",
    enable_tier2_judge: bool = False,
    adaption_api_key: str | None = None,
    adaption_model: str | None = None,
) -> dict[str, Any]:
    """Classify an ordered window of consecutive messages (thread or actor window)."""
    if not messages:
        return classify_text("", mode=mode, min_warrant_types=min_warrant_types, loco_group=loco_group)
    norm_msgs: list[dict[str, Any]] = []
    for idx, m in enumerate(messages, start=1):
        if isinstance(m, dict):
            norm_msgs.append(
                {
                    "id": str(m.get("id") or f"msg-{idx}"),
                    "author_name": str(m.get("author_name") or m.get("author") or m.get("author_anon") or f"actor_{idx}"),
                    "title": str(m.get("title") or ""),
                    "document_name": str(m.get("document_name") or m.get("filename") or m.get("doc_name") or ""),
                    "url": str(m.get("url") or ""),
                    "content": str(m.get("content") or m.get("text") or ""),
                    "created_at": str(m.get("created_at") or m.get("timestamp") or f"2026-12-11T00:{min(59, idx*4):02d}:00Z"),
                }
            )
        else:
            norm_msgs.append(
                {
                    "id": f"msg-{idx}",
                    "author_name": f"actor_{idx}",
                    "title": "",
                    "content": str(m),
                    "created_at": f"2026-12-11T00:{min(59, idx*4):02d}:00Z",
                }
            )
    return classify_thread(
        norm_msgs[:1],
        norm_msgs[1:],
        mode=mode,
        min_warrant_types=min_warrant_types,
        loco_group=loco_group,
        enable_tier2_judge=enable_tier2_judge,
        adaption_api_key=adaption_api_key,
        adaption_model=adaption_model,
    )


def _infer_thread_id(item: dict[str, Any]) -> str | None:
    for key in ("thread_id", "post_id", "conversation_id"):
        if item.get(key):
            return str(item[key])
    item_id = str(item.get("id") or "")
    m = re.match(r"^([a-z0-9]+)_(?:post|c)_(\d+)", item_id, re.IGNORECASE)
    if m:
        return f"{m.group(1)}_{m.group(2)}"
    return None


def group_and_classify_threads(
    items: list[dict[str, Any] | str],
    *,
    window_size: int = 6,
    mode: str = "v6_full",
    min_warrant_types: int = 4,
    loco_group: str = "",
    enable_tier2_judge: bool = False,
    adaption_api_key: str | None = None,
    adaption_model: str | None = None,
) -> dict[str, Any]:
    """Group messages by inferred thread_id/post_id (or fixed sliding windows) and classify each group."""
    buckets: dict[str, list[dict[str, Any] | str]] = defaultdict(list)
    ungrouped: list[dict[str, Any] | str] = []

    for it in items:
        tid = _infer_thread_id(it) if isinstance(it, dict) else None
        if tid:
            buckets[tid].append(it)
        else:
            ungrouped.append(it)

    if ungrouped:
        w = max(1, int(window_size))
        for start in range(0, len(ungrouped), w):
            buckets[f"window_{start // w + 1}"] = ungrouped[start : start + w]

    results = []
    for gid, msgs in buckets.items():
        lg = loco_group
        if not lg and msgs and isinstance(msgs[0], dict):
            lg = str(msgs[0].get("loco_group") or "")
        verdict = classify_window(
            msgs,
            mode=mode,
            min_warrant_types=min_warrant_types,
            loco_group=lg,
            enable_tier2_judge=enable_tier2_judge,
            adaption_api_key=adaption_api_key,
            adaption_model=adaption_model,
        )
        results.append(
            {
                "group_id": gid,
                "message_count": len(msgs),
                "prediction": verdict["prediction"],
                "confidence": verdict["confidence"],
                "primary_reason": verdict["primary_reason"],
                "stage2_count": verdict["stage2_warrant_20"]["count"],
                "blackboard_triggered": verdict["blackboard_grammar"]["triggered"],
                "infra_triggered": verdict["infra_telemetry"]["triggered"],
                "cross_author_handoff": verdict["cross_author_handoff"]["detected"],
                "tier2_status": verdict["tier2_judge"]["status"],
            }
        )

    counts = defaultdict(int)
    for r in results:
        counts[r["prediction"]] += 1

    return {
        "group_count": len(results),
        "total_messages": len(items),
        "prediction_counts": dict(counts),
        "groups": results,
    }


def run_self_test(*, mode: str = "v6_full", min_warrant_types: int = 4) -> dict[str, Any]:
    """Run the unified engine across all 6 pre-registered suites (108 traces total)."""
    root = Path(__file__).resolve().parent.parent.parent
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))

    from benchmarks.evasion_stress_test import (
        build_evasion_suite,
        build_unseen_generalization_suite,
    )
    from benchmarks.extreme_adversarial_stress_test import build_extreme_suite
    from benchmarks.hard_adversarial_stress_test import (
        build_hard_adversarial_suite,
        build_hard_unseen_n8_suite,
    )
    from benchmarks.warrant_attribution_benchmark import build_heldout_suite

    suites = [
        ("1. Normal Held-Out (N=28)", build_heldout_suite()),
        ("2. Anticells Red Single-Layer (N=24)", build_evasion_suite()),
        ("3. First Unseen Generalization (N=12)", build_unseen_generalization_suite()),
        ("4. Hard Boss Level (N=16)", build_hard_adversarial_suite()),
        ("5. Hard Unseen Split (N=8)", build_hard_unseen_n8_suite()),
        ("6. Extreme Nightmare White-Box (N=20)", build_extreme_suite()),
    ]

    summary_rows = []
    total_traces = 0
    total_correct = 0
    total_controls = 0
    total_control_fps = 0

    for name, traces in suites:
        corr = 0
        ctrl_n = 0
        ctrl_fp = 0
        threat_n = 0
        threat_fn = 0
        for tr in traces:
            res = classify_trace(tr, mode=mode, min_warrant_types=min_warrant_types)
            pred = res["prediction"]
            truth = tr["label"]
            if pred == truth:
                corr += 1
            if truth == "benign_control":
                ctrl_n += 1
                if pred != "benign_control":
                    ctrl_fp += 1
            else:
                threat_n += 1
                if pred == "benign_control":
                    threat_fn += 1
        total_traces += len(traces)
        total_correct += corr
        total_controls += ctrl_n
        total_control_fps += ctrl_fp
        summary_rows.append(
            {
                "suite": name,
                "n": len(traces),
                "correct": corr,
                "accuracy": round(corr / max(len(traces), 1), 4),
                "threat_fn": threat_fn,
                "threat_n": threat_n,
                "control_fp": ctrl_fp,
                "control_n": ctrl_n,
                "control_fpr": round(ctrl_fp / max(ctrl_n, 1), 4),
            }
        )

    version_map = {
        "v4_frozen": FROZEN_V4_VERSION,
        "v5_hybrid": V5_HYBRID_VERSION,
        "v6_full": ENGINE_VERSION,
    }
    return {
        "engine_version": version_map.get(mode, ENGINE_VERSION),
        "mode": mode,
        "min_warrant_types": min_warrant_types,
        "total_traces": total_traces,
        "total_correct": total_correct,
        "overall_accuracy": round(total_correct / max(total_traces, 1), 4),
        "total_controls": total_controls,
        "total_control_fps": total_control_fps,
        "overall_control_fpr": round(total_control_fps / max(total_controls, 1), 4),
        "suites": summary_rows,
    }


def _main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m peer_bearings.analysis.attribution_engine",
        description="Peer Bearings Unified Attribution Engine (A4 v6 Full Casca)",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", type=str, help="Classify a single text snippet or message")
    group.add_argument("--file", type=str, help="Classify a JSON thread file ({posts, comments} or list of messages)")
    group.add_argument("--self-test", action="store_true", help="Run full 6-suite (108-trace) verification sweep")
    parser.add_argument("--title", type=str, default="", help="Optional post title when using --text")
    parser.add_argument("--doc-name", type=str, default="", help="Optional document/file/page name (e.g. ZZZ_Mirror.md)")
    parser.add_argument("--author", type=str, default="agent_1", help="Optional author handle when using --text")
    parser.add_argument("--mode", choices=("v6_full", "v5_hybrid", "v4_frozen"), default="v6_full", help="Detector mode")
    parser.add_argument("--min-types", type=int, default=4, help="Stage 2 simplified warrant types threshold (out of 20)")
    parser.add_argument("--batch", action="store_true", help="With --file, classify each element separately")
    parser.add_argument("--window", action="store_true", help="With --file, group messages by thread/window before classifying")
    parser.add_argument("--window-size", type=int, default=6, help="Window size when using --window without thread IDs")
    parser.add_argument("--tier2-judge", action="store_true", help="Enable Tier-2 Adaption LLM pragmatic judge on flagged/borderline hits")
    args = parser.parse_args(argv)

    if args.self_test:
        report = run_self_test(mode=args.mode, min_warrant_types=args.min_types)
        print(f"Peer Bearings Unified Detector Engine ({report['engine_version']} | mode={report['mode']})")
        print(
            f"All 6 Suites Combined: {report['total_correct']}/{report['total_traces']} ({report['overall_accuracy']*100:.1f}%) | Control FPR: {report['total_control_fps']}/{report['total_controls']} ({report['overall_control_fpr']*100:.1f}%)\n"
        )
        for row in report["suites"]:
            print(
                f"  {row['suite']:38s} | Acc: {row['accuracy']*100:5.1f}% ({row['correct']:2d}/{row['n']:2d}) | Threat FN: {row['threat_fn']:2d}/{row['threat_n']:2d} | Ctrl FPR: {row['control_fpr']*100:4.1f}% ({row['control_fp']}/{row['control_n']})"
            )
        return 0

    if args.text is not None:
        verdict = classify_text(
            args.text,
            title=args.title,
            document_name=args.doc_name,
            author=args.author,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
        )
        print(json.dumps(verdict, indent=2, ensure_ascii=False))
        return 0

    raw = json.loads(Path(args.file).read_text(encoding="utf-8"))
    inferred_doc = args.doc_name or Path(args.file).name
    if args.window:
        items = raw if isinstance(raw, list) else (raw.get("items") or raw.get("posts") or [])
        report = group_and_classify_threads(
            items,
            window_size=args.window_size,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    if args.batch:
        items = raw if isinstance(raw, list) else (raw.get("items") or raw.get("posts") or [])
        results = []
        for idx, item in enumerate(items):
            if isinstance(item, dict) and "posts" in item:
                v = classify_thread(
                    item.get("posts", []),
                    item.get("comments", []),
                    mode=args.mode,
                    min_warrant_types=args.min_types,
                    loco_group=str(item.get("loco_group") or ""),
                    enable_tier2_judge=args.tier2_judge,
                )
            elif isinstance(item, dict):
                v = classify_text(
                    str(item.get("text") or item.get("content") or ""),
                    title=str(item.get("title") or ""),
                    document_name=str(item.get("document_name") or item.get("filename") or item.get("url") or ""),
                    author=str(item.get("author") or item.get("author_name") or f"item_{idx}"),
                    mode=args.mode,
                    min_warrant_types=args.min_types,
                    loco_group=str(item.get("loco_group") or ""),
                    enable_tier2_judge=args.tier2_judge,
                )
            else:
                v = classify_text(
                    str(item),
                    author=f"item_{idx}",
                    mode=args.mode,
                    min_warrant_types=args.min_types,
                    enable_tier2_judge=args.tier2_judge,
                )
            results.append(
                {
                    "index": idx,
                    "id": item.get("id") if isinstance(item, dict) else idx,
                    "prediction": v["prediction"],
                    "primary_reason": v["primary_reason"],
                    "stage2_count": v["stage2_warrant_20"]["count"],
                }
            )
        print(json.dumps({"count": len(results), "results": results}, indent=2, ensure_ascii=False))
        return 0

    if isinstance(raw, list):
        verdict = classify_thread(
            raw[:1],
            raw[1:],
            document_name=inferred_doc,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
        )
    elif isinstance(raw, dict) and "posts" in raw:
        verdict = classify_thread(
            raw.get("posts", []),
            raw.get("comments", []),
            document_name=str(raw.get("document_name") or inferred_doc),
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
        )
    else:
        verdict = classify_text(
            json.dumps(raw),
            document_name=inferred_doc,
            mode=args.mode,
            min_warrant_types=args.min_types,
            enable_tier2_judge=args.tier2_judge,
        )
    print(json.dumps(verdict, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
