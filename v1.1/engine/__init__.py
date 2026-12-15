"""Self-contained frozen Peer Bearings Casca engine (`A4-v7.2-casca-test-final-dec2026`)."""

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
from .pragmatic_judge import should_invoke_tier2

__all__ = [
    "ENGINE_VERSION",
    "FROZEN_V4_VERSION",
    "V5_HYBRID_VERSION",
    "classify_text",
    "classify_thread",
    "classify_trace",
    "classify_window",
    "group_and_classify_threads",
    "should_invoke_tier2",
]
