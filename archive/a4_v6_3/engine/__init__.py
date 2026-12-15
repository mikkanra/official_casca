"""Frozen Casca Attribution Engine (`A4-v6.3-final-casca-dec2026`)."""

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

__all__ = [
    "ENGINE_VERSION",
    "FROZEN_V4_VERSION",
    "V5_HYBRID_VERSION",
    "classify_text",
    "classify_thread",
    "classify_trace",
    "classify_window",
    "group_and_classify_threads",
]
