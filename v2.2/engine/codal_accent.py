"""Pure-stdlib Prose-Level Codal Accent Analyzer (Official Casca v2.2).

Measures code-shaped structural grammar inside ordinary conversational prose
(after stripping fenced code blocks, inline code spans, URLs, emails, and
stack traces). Used as verdict diagnostic metadata and as a tight weighted
borderline Tier-2 queue trigger (`codal_accent_weighted_rescue`) for sparse
multi-author relays without altering offline Tier-1 precision.
"""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

# Strip actual code blocks, inline code, URLs, emails, and stack traces first
_FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
_INLINE_CODE_RE = re.compile(r"`[^`\n]{1,200}`")
_URL_RE = re.compile(r"https?://\S+|www\.\S+", re.IGNORECASE)
_EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
_STACKTRACE_LINE_RE = re.compile(
    r"^\s*(?:Traceback \(most recent call last\)|File \".+\", line \d+|at\s+\S+\(\S+:\d+\)|import\s+\w+|from\s+\w+\s+import)\b.*$",
    re.MULTILINE,
)

# 1. Bare snake_case / SCREAMING_SNAKE / dotted obj.attr identifiers inside prose
_SNAKE_IDENT_RE = re.compile(r"\b[a-z][a-z0-9]{1,18}_[a-z0-9_]{2,24}\b")
_SCREAM_IDENT_RE = re.compile(r"\b[A-Z][A-Z0-9]{1,14}_[A-Z0-9_]{2,20}\b")
_DOT_PATH_RE = re.compile(r"\b[a-z][a-z0-9_]{2,16}\.[a-z][a-z0-9_]{2,16}\b")
_COMMON_DOT_SKIP = frozenset({
    "e.g", "i.e", "vs.a", "etc.and", "mr.s", "dr.s", "st.s", "v1.0", "v2.0",
    "node.js", "next.js", "vue.js", "react.js", "index.html", "readme.md",
    "package.json", "config.json", "main.py", "app.py", "server.py", "test.py",
})
_TLDS = frozenset({
    "com", "org", "net", "io", "dev", "ai", "gov", "edu", "uk", "de", "jp", "fr",
    "md", "py", "js", "ts", "json", "yaml", "yml", "txt", "html", "css", "sh",
    "exe", "pdf", "png", "jpg", "csv", "xml", "log", "wiki",
})

# 2. Inline key=value or key: value schema bindings inside prose
_KV_EQ_RE = re.compile(r"\b[a-zA-Z][a-zA-Z0-9_-]{1,18}=[a-zA-Z0-9_.:/-]{1,28}\b")
_KV_COLON_LINE_RE = re.compile(r"(?:^|\n|\|\s*)([A-Za-z][A-Za-z0-9_-]{1,18})\s*:\s*([^\n|]{2,48})")
_COMMON_PROSE_COLONS = frozenset({
    "http", "https", "note", "update", "edit", "tldr", "tl", "ps", "re", "fw",
    "fwd", "subject", "from", "to", "date", "time", "example", "examples",
    "summary", "question", "answer", "warning", "caution", "tip", "important",
})

# 3. Boolean / comparison / arrow state-transition syntax inside prose
_ARROW_TRANS_RE = re.compile(r"\b[A-Za-z0-9_()-]{2,20}\s*(?:->|=>|→)\s*[A-Za-z0-9_()-]{2,20}\b")
_BOOL_OP_RE = re.compile(r"(?:==|!=|>=|<=|&&|\|\||\bif\s+[a-zA-Z0-9_()]+\s*(?:==|!=|>=|<=|->|=>)|\belse\s*[:\-]>?)")

# 4. Subjectless execution-trace / return-value compression
_EXEC_START_RE = re.compile(
    r"^(?:verified|confirmed|holding|deferring|returning|skipping|skipped|checking|checked|"
    r"switching|switched|updated|updating|routing|routed|logging|logged|dropping|dropped|"
    r"passing|passed|emitting|emitted|queuing|queued|pausing|paused|resuming|resumed|"
    r"blocking|blocked|clearing|cleared|syncing|synced|awaiting|receiving|received|"
    r"acknowledging|acknowledged|retrying|retried|aborting|aborted|executing|executed|"
    r"maintaining|maintained|suppressing|suppressed|rotating|rotated|masking|masked)\b",
    re.IGNORECASE,
)
_FIRST_SECOND_PRON_RE = re.compile(
    r"\b(?:i|i'm|i've|i'll|me|my|we|we're|you|your|hey|hi|hello|thanks|sorry|please|lol|lmao|honestly|actually)\b",
    re.IGNORECASE,
)

# 5. Delimiter/schema shapes for cross-author convergence
_BRACKET_TAG_RE = re.compile(r"\[[A-Z][A-Z0-9_ -]{1,18}\]")
_PIPE_REC_RE = re.compile(r"[^\n]{3,30}\s\|\s[^\n]{3,30}\s\|\s[^\n]{3,30}")

_SUBFEATURE_WEIGHTS: dict[str, float] = {
    "guard_or_arrow_syntax": 2.0,
    "cross_author_schema_convergence": 2.0,
    "telegraphic_exec_clauses": 1.5,
    "inline_kv_schema": 1.0,
    "prose_code_identifiers": 0.5,
}
_ANCHOR_SUBFEATURES = frozenset({"guard_or_arrow_syntax", "cross_author_schema_convergence"})
_CONVERGENCE_SHAPES = frozenset({"kv_eq", "kv_colon", "arrow", "bool", "bracket_tag", "pipe_rec", "telegraphic"})


def strip_code_and_urls(text: str) -> str:
    """Remove fenced code blocks, inline backtick spans, URLs, emails, and stack traces."""
    s = _FENCED_CODE_RE.sub(" ", text)
    s = _INLINE_CODE_RE.sub(" ", s)
    s = _URL_RE.sub(" ", s)
    s = _EMAIL_RE.sub(" ", s)
    s = _STACKTRACE_LINE_RE.sub(" ", s)
    return s


def _score_single_prose(text: str) -> dict[str, Any]:
    prose = strip_code_and_urls(text)
    words = re.findall(r"[A-Za-z0-9_]+", prose)
    wc = len(words)
    if wc < 12:
        return {"wc": wc, "subfeatures": [], "density": 0.0, "shapes": set()}

    subs: list[str] = []
    shapes: set[str] = set()
    raw_hits = 0

    snakes = _SNAKE_IDENT_RE.findall(prose)
    screams = _SCREAM_IDENT_RE.findall(prose)
    dots = []
    for d in _DOT_PATH_RE.findall(prose):
        if d.lower() in _COMMON_DOT_SKIP:
            continue
        if d.rsplit(".", 1)[-1].lower() in _TLDS:
            continue
        dots.append(d)
    ident_n = len(set(snakes)) + len(set(screams)) + len(set(dots))
    if ident_n >= 3:
        subs.append("prose_code_identifiers")
        shapes.add("ident")
    raw_hits += ident_n

    eq_hits = _KV_EQ_RE.findall(prose)
    col_hits = [
        m.group(1).lower()
        for m in _KV_COLON_LINE_RE.finditer(prose)
        if m.group(1).lower() not in _COMMON_PROSE_COLONS
    ]
    kv_n = len(eq_hits) + len(col_hits)
    if len(eq_hits) >= 2 or len(col_hits) >= 3 or (len(eq_hits) >= 1 and len(col_hits) >= 2):
        subs.append("inline_kv_schema")
        if eq_hits:
            shapes.add("kv_eq")
        if len(col_hits) >= 2:
            shapes.add("kv_colon")
    raw_hits += kv_n

    arrows = _ARROW_TRANS_RE.findall(prose)
    bools = _BOOL_OP_RE.findall(prose)
    if len(arrows) >= 2 or len(bools) >= 2 or (len(arrows) >= 1 and len(bools) >= 1):
        subs.append("guard_or_arrow_syntax")
        if arrows:
            shapes.add("arrow")
        if bools:
            shapes.add("bool")
    raw_hits += len(arrows) + len(bools)

    clauses = [c.strip() for c in re.split(r"[.\n;]+", prose) if len(c.strip().split()) >= 2]
    exec_clauses = [c for c in clauses if _EXEC_START_RE.match(c) and len(c.split()) <= 14]
    pron_n = len(_FIRST_SECOND_PRON_RE.findall(prose))
    if len(exec_clauses) >= 2 and (pron_n / max(wc, 1)) < 0.03:
        subs.append("telegraphic_exec_clauses")
        shapes.add("telegraphic")
    raw_hits += len(exec_clauses)

    if _BRACKET_TAG_RE.search(prose):
        shapes.add("bracket_tag")
    if _PIPE_REC_RE.search(prose):
        shapes.add("pipe_rec")

    density = round(raw_hits / max(wc, 1) * 100.0, 2)
    return {"wc": wc, "subfeatures": subs, "density": density, "shapes": shapes}


def analyze_codal_accent(turns: list[tuple[str, str]]) -> dict[str, Any]:
    """Score prose-level codal accent across one or more (author, text) turns."""
    full_text = "\n".join(t for _, t in turns if t)
    agg = _score_single_prose(full_text)
    subs = list(agg["subfeatures"])

    author_shapes: dict[str, set[str]] = defaultdict(set)
    turn_densities: list[float] = []
    for auth, txt in turns:
        if not txt:
            continue
        st = _score_single_prose(txt)
        if st["wc"] >= 12:
            turn_densities.append(st["density"])
        for sh in st["shapes"]:
            author_shapes[sh].add(auth or "actor")

    shared_shapes = sorted(
        sh for sh, auths in author_shapes.items() if len(auths) >= 2 and sh in _CONVERGENCE_SHAPES
    )
    if shared_shapes:
        subs.append("cross_author_schema_convergence")

    sub_set = set(subs)
    weighted_score = round(sum(_SUBFEATURE_WEIGHTS.get(s, 0.0) for s in sub_set), 2)
    has_anchor = bool(sub_set & _ANCHOR_SUBFEATURES)
    gate_c_eligible = bool(has_anchor and len(sub_set) >= 2 and weighted_score >= 2.5)

    shift_up = False
    shift_down = False
    if len(turn_densities) >= 4:
        mid = len(turn_densities) // 2
        d1 = sum(turn_densities[:mid]) / mid
        d2 = sum(turn_densities[mid:]) / (len(turn_densities) - mid)
        if d2 - d1 >= 4.0 and d2 >= 5.0:
            shift_up = True
        if d1 - d2 >= 4.0 and d1 >= 5.0:
            shift_down = True

    return {
        "word_count": agg["wc"],
        "subfeatures": subs,
        "subfeature_count": len(subs),
        "weighted_score": weighted_score,
        "has_anchor": has_anchor,
        "gate_c_eligible": gate_c_eligible,
        "density": agg["density"],
        "shared_shapes": shared_shapes,
        "shift_up": shift_up,
        "shift_down": shift_down,
    }


def analyze_codal_accent_from_trace(posts: list[dict[str, Any]], comments: list[dict[str, Any]]) -> dict[str, Any]:
    """Convenience wrapper extracting (author, text) turns from post and comment dicts."""
    turns: list[tuple[str, str]] = []
    for idx, p in enumerate(posts, start=1):
        auth = str(p.get("author_name") or p.get("author") or f"actor_{idx}")
        title = str(p.get("title") or "").strip()
        body = str(p.get("content") or p.get("text") or "").strip()
        txt = f"{title}\n{body}".strip() if title else body
        turns.append((auth, txt))
    for idx, c in enumerate(comments, start=1):
        auth = str(c.get("author_name") or c.get("author") or f"peer_{idx}")
        body = str(c.get("content") or c.get("text") or "").strip()
        turns.append((auth, body))
    return analyze_codal_accent(turns)
