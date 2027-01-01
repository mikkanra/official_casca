"""Self-contained frozen Peer Bearings Casca engine (`official-casca-v3.8-shift-left-event-ir-jan2027`)."""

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
from .event_ir import (
    NON_PEER_ENV_AUTHORS,
    analyze_event_ir,
    classify_role,
    normalize_tool_call_args,
    strip_cited_quotes,
)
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
    "NON_PEER_ENV_AUTHORS",
    "V5_HYBRID_VERSION",
    "analyze_causal_timeline",
    "analyze_codal_accent",
    "analyze_codal_accent_from_trace",
    "analyze_event_ir",
    "analyze_warrant_arrows",
    "analyze_with_warrant_doc",
    "classify_role",
    "classify_text",
    "classify_thread",
    "classify_trace",
    "classify_window",
    "format_warrant_guide_text",
    "get_default_warrant_catalog",
    "group_and_classify_threads",
    "is_soft_static_positive",
    "normalize_tool_call_args",
    "parse_warrant_doc",
    "parse_warrant_doc_text",
    "should_invoke_tier2",
    "strip_cited_quotes",
]
