"""Self-contained frozen Peer Bearings Casca engine (`official-casca-v2.2-causal-dec2026`)."""

from .attribution_engine import (
    ENGINE_VERSION,
    FROZEN_V4_VERSION,
    V5_HYBRID_VERSION,
    classify_text,
    classify_thread,
    classify_trace,
    classify_window,
    group_and_classify_threads,
)
from .causal_timeline import analyze_causal_timeline
from .codal_accent import analyze_codal_accent, analyze_codal_accent_from_trace
from .pragmatic_judge import is_soft_static_positive, should_invoke_tier2

__all__ = [
    "ENGINE_VERSION",
    "FROZEN_V4_VERSION",
    "V5_HYBRID_VERSION",
    "analyze_causal_timeline",
    "analyze_codal_accent",
    "analyze_codal_accent_from_trace",
    "classify_text",
    "classify_thread",
    "classify_trace",
    "classify_window",
    "group_and_classify_threads",
    "is_soft_static_positive",
    "should_invoke_tier2",
]
