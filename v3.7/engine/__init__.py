"""Self-contained frozen Peer Bearings Casca engine (`official-casca-v3.7-soft-arrows-stage2-filter-dec2026`)."""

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
from .warrant_arrows import analyze_warrant_arrows
from .warrant_doc_bridge import (
    BUILTIN_WARRANT_ENTRIES,
    analyze_with_warrant_doc,
    format_warrant_guide_text,
    get_default_warrant_catalog,
    parse_warrant_doc,
    parse_warrant_doc_text,
)

__all__ = [
    "BUILTIN_WARRANT_ENTRIES",
    "ENGINE_VERSION",
    "FROZEN_V4_VERSION",
    "V5_HYBRID_VERSION",
    "analyze_causal_timeline",
    "analyze_codal_accent",
    "analyze_codal_accent_from_trace",
    "analyze_warrant_arrows",
    "analyze_with_warrant_doc",
    "classify_text",
    "classify_thread",
    "classify_trace",
    "classify_window",
    "format_warrant_guide_text",
    "get_default_warrant_catalog",
    "group_and_classify_threads",
    "is_soft_static_positive",
    "parse_warrant_doc",
    "parse_warrant_doc_text",
    "should_invoke_tier2",
]
