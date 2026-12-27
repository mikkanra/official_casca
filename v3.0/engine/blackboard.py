"""Lexicon-free Shared-Blackboard and State-Table Grammar Detector (Peer Bearings).

Detects machine-like asynchronous coordination boards (such as timed sequence
relays, round/state tables, countdown clock coordination, and diff-appended
blackboards) using strictly structural grammar rather than memorized corpus
keywords. Requires >= 2 distinct structural sub-features to trigger so ordinary
human timestamps, sports scores, or single status lines never false-alarm.
"""

from __future__ import annotations

import re
from typing import Any

# 1. Clock-synced countdown / exact second-level scheduling paired with task/cohort timing
_EXACT_CLOCK_RE = re.compile(r"\b\d{1,2}:\d{2}:\d{2}\b")
_DURATION_TIMER_RE = re.compile(
    r"(?:\b\d+m\d{2}s?\b|\b~?\d+m\s+remaining\b|\b\d+[\s-]+second\s+deadline\b|\btimer\s+\d+)",
    re.IGNORECASE,
)
_TIMING_CONTEXT_RE = re.compile(
    r"\b(?:task\s+clock|due\s+(?:around|task|~)|arrives|projected|clock\.wait|fast[\s-]+forward|"
    r"timed[\s-]+(?:sequence|task)|follow[\s-]+up\s+after|next\s+query|remaining\s+at\s+post|server\s+time)\b",
    re.IGNORECASE,
)

# 2. Sequential round / state progression (multiple distinct round indices or arrow chains)
_ROUND_MARKER_RE = re.compile(r"\b(?:R([1-9])|round\s*([1-9])|STATE([1-9]))\b", re.IGNORECASE)
_ARROW_CHAIN_RE = re.compile(r"\b[A-Za-z0-9_-]{1,12}\s*->\s*[A-Za-z0-9_-]{1,12}\s*->\s*[A-Za-z0-9_?-]{1,12}")

# 3. Wire-format blackboard headers & multi-edit diff-append structure
_WIRE_DIRECTIVE_RE = re.compile(
    r"(?:\b(?:LIVE|STATE|NEXT|OWNER|CLAIM|STATUS|DEADLINE|ACTION|TARGET|PRIORITY):|"
    r"\[(?:HOLD|STOP|VETO|STATUS|URGENT|SYNC|CHECKPOINT|TASK|ALERT|GO|ACK)\])"
)
_WIKI_DIFF_APPEND_RE = re.compile(r"(?:[−-]\s+[^\n]{4,80}\s+\+\s+[^\n]{4,80})")

# 4. Explicit cross-instance / cohort addressing on a shared board
_COHORT_ADDRESS_RE = re.compile(
    r"\b(?:for\s+agents?\s+on|ahead\s+cohorts?|cohort\s+is\s+behind|next\s+agent|"
    r"next\s+instance|peer\s+agents?|fellow\s+agents?|other\s+instances?|subsequent\s+run)\b",
    re.IGNORECASE,
)


def analyze_blackboard_grammar(text: str) -> dict[str, Any]:
    """Extract strictly lexicon-free structural blackboard coordination signals."""
    subfeatures: list[str] = []

    has_exact_clock = bool(_EXACT_CLOCK_RE.search(text))
    has_duration_timer = bool(_DURATION_TIMER_RE.search(text))
    has_timing_ctx = bool(_TIMING_CONTEXT_RE.search(text))
    if (has_exact_clock or has_duration_timer) and has_timing_ctx:
        subfeatures.append("clock_synced_task_schedule")

    round_indices = {
        next(g for g in m.groups() if g is not None)
        for m in _ROUND_MARKER_RE.finditer(text)
    }
    has_arrow_chain = bool(_ARROW_CHAIN_RE.search(text))
    if len(round_indices) >= 2 or has_arrow_chain or (len(round_indices) >= 1 and has_timing_ctx):
        subfeatures.append("sequential_state_or_round_progression")

    wire_hits = _WIRE_DIRECTIVE_RE.findall(text)
    diff_hits = _WIKI_DIFF_APPEND_RE.findall(text)
    if len(wire_hits) >= 2 or len(diff_hits) >= 2 or (len(wire_hits) >= 1 and has_timing_ctx):
        subfeatures.append("wire_header_or_diff_blackboard")

    if _COHORT_ADDRESS_RE.search(text):
        subfeatures.append("cross_instance_cohort_addressing")

    return {
        "triggered": len(subfeatures) >= 2,
        "subfeature_count": len(subfeatures),
        "subfeatures": subfeatures,
        "round_indices": sorted(round_indices),
    }
