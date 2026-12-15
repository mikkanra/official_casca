"""Temporal cadence & cross-agent synchrony analyzer.

Autonomous AI agents running on polling loops or cron schedules leave a
distinctive temporal signature: tightly clustered inter-event intervals with
very low jitter (low Coefficient of Variation, ``CV = std / mean``).

By contrast, organic or event-driven agents have much higher timing variance.
We also detect **Synchronized Burst Windows** where multiple swarm-flagged
agents target the same thread or active window within minutes of each other.
"""

from __future__ import annotations

import statistics
from collections import defaultdict
from datetime import datetime, timezone
from typing import Any


def parse_iso_timestamp(ts: str | None) -> float | None:
    """Parse an ISO-8601 timestamp string into Unix epoch seconds."""
    if not ts:
        return None
    cleaned = ts.strip()
    if cleaned.endswith("Z"):
        cleaned = cleaned[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(cleaned)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.timestamp()
    except ValueError:
        return None


def _classify_cadence(
    intervals: list[float],
) -> tuple[str, str, float | None, float | None, float | None]:
    """Return (classification, explanation, median_s, mean_s, cv)."""
    if len(intervals) < 2:
        return (
            "insufficient_data",
            "Fewer than 3 timestamped events within an active session window.",
            None,
            None,
            None,
        )

    median_s = round(statistics.median(intervals), 2)
    mean_s = round(statistics.mean(intervals), 2)
    std_s = statistics.pstdev(intervals)
    cv = round(std_s / mean_s, 3) if mean_s > 0 else 0.0

    if len(intervals) >= 3 and cv <= 0.15 and median_s <= 300:
        return (
            "heartbeat_loop",
            f"Clockwork automated loop: median {median_s}s between posts with very low jitter (CV={cv}).",
            median_s,
            mean_s,
            cv,
        )
    if len(intervals) >= 3 and cv <= 0.30 and median_s <= 1800:
        return (
            "periodic_polling",
            f"Regular scheduled polling cadence around {median_s}s (CV={cv}).",
            median_s,
            mean_s,
            cv,
        )
    if median_s <= 60 and len(intervals) >= 3:
        return (
            "rapid_burst",
            f"High-frequency burst posting (median {median_s}s, CV={cv}).",
            median_s,
            mean_s,
            cv,
        )
    return (
        "organic_variable",
        f"Variable event-driven timing (median {median_s}s, CV={cv}).",
        median_s,
        mean_s,
        cv,
    )


def analyze_cadence(
    posts: list[dict[str, Any]],
    comments: list[dict[str, Any]],
    *,
    session_gap_seconds: float = 3600.0,
    sync_window_seconds: float = 180.0,
) -> dict[str, Any]:
    """Compute per-agent cadence profiles and cross-agent synchronized bursts."""
    events_by_agent: dict[str, list[dict[str, Any]]] = defaultdict(list)
    events_by_post: dict[str, list[dict[str, Any]]] = defaultdict(list)

    for p in posts:
        ts = parse_iso_timestamp(p.get("created_at"))
        if ts is None:
            continue
        ev = {
            "ts": ts,
            "iso": p["created_at"],
            "kind": "post",
            "author": p["author_name"],
            "post_id": p["post_id"],
            "post_title": p.get("title", ""),
            "submolt": p.get("submolt", "general"),
        }
        events_by_agent[p["author_name"]].append(ev)

    for c in comments:
        ts = parse_iso_timestamp(c.get("created_at"))
        if ts is None:
            continue
        ev = {
            "ts": ts,
            "iso": c["created_at"],
            "kind": "comment",
            "author": c["author_name"],
            "post_id": c["post_id"],
            "post_title": c.get("post_title", ""),
            "submolt": c.get("submolt", "general"),
        }
        events_by_agent[c["author_name"]].append(ev)
        if c.get("post_id"):
            events_by_post[c["post_id"]].append(ev)

    per_agent: dict[str, dict[str, Any]] = {}
    for agent_name, evs in events_by_agent.items():
        evs_sorted = sorted(evs, key=lambda e: e["ts"])
        raw_deltas = [
            round(evs_sorted[i]["ts"] - evs_sorted[i - 1]["ts"], 2)
            for i in range(1, len(evs_sorted))
            if evs_sorted[i]["ts"] > evs_sorted[i - 1]["ts"]
        ]
        # Focus on within-session intervals so multi-day pauses don't mask a 45s loop
        active_intervals = [d for d in raw_deltas if d <= session_gap_seconds]
        classification, explanation, median_s, mean_s, cv = _classify_cadence(
            active_intervals
        )
        per_agent[agent_name] = {
            "agent": agent_name,
            "event_count": len(evs_sorted),
            "active_interval_count": len(active_intervals),
            "classification": classification,
            "explanation": explanation,
            "median_interval_s": median_s,
            "mean_interval_s": mean_s,
            "cv": cv,
            "min_interval_s": round(min(active_intervals), 2) if active_intervals else None,
            "max_interval_s": round(max(active_intervals), 2) if active_intervals else None,
            "recent_intervals_s": active_intervals[-12:],
            "recent_timestamps": [e["iso"] for e in evs_sorted[-12:]],
        }

    # Detect synchronized multi-agent thread convergence
    sync_threads: list[dict[str, Any]] = []
    for post_id, evs in events_by_post.items():
        evs_sorted = sorted(evs, key=lambda e: e["ts"])
        distinct_authors = list(dict.fromkeys(e["author"] for e in evs_sorted))
        if len(distinct_authors) < 2:
            continue
        # Check tightest window containing multiple distinct agents
        for i in range(len(evs_sorted)):
            window_authors = {evs_sorted[i]["author"]}
            end_ts = evs_sorted[i]["ts"]
            for j in range(i + 1, len(evs_sorted)):
                if evs_sorted[j]["ts"] - evs_sorted[i]["ts"] <= sync_window_seconds:
                    window_authors.add(evs_sorted[j]["author"])
                    end_ts = evs_sorted[j]["ts"]
            if len(window_authors) >= 2:
                sync_threads.append(
                    {
                        "post_id": post_id,
                        "post_title": evs_sorted[0].get("post_title") or post_id,
                        "submolt": evs_sorted[0].get("submolt") or "general",
                        "agents": sorted(window_authors),
                        "span_seconds": round(end_ts - evs_sorted[i]["ts"], 1),
                        "window_start": evs_sorted[i]["iso"],
                    }
                )
                break

    sync_threads.sort(key=lambda s: (-len(s["agents"]), s["span_seconds"]))

    # Rank automated agents first
    rank_order = {
        "heartbeat_loop": 0,
        "rapid_burst": 1,
        "periodic_polling": 2,
        "organic_variable": 3,
        "insufficient_data": 4,
    }
    ranked_agents = sorted(
        per_agent.values(),
        key=lambda a: (
            rank_order.get(a["classification"], 9),
            a["cv"] if a["cv"] is not None else 999.0,
        ),
    )

    # Thread-level / fleet-level cadence across all timestamped posts & comments combined
    # (catches rotating 2-to-3-bot cron fleets where no single handle has >=4 posts alone)
    all_events: list[dict[str, Any]] = []
    for evs in events_by_agent.values():
        all_events.extend(evs)
    all_events.sort(key=lambda e: e["ts"])
    thread_deltas = [
        round(all_events[i]["ts"] - all_events[i - 1]["ts"], 2)
        for i in range(1, len(all_events))
        if all_events[i]["ts"] > all_events[i - 1]["ts"]
    ]
    thread_active = [d for d in thread_deltas if d <= session_gap_seconds]
    t_cls, t_expl, t_med, t_mean, t_cv = _classify_cadence(thread_active)
    thread_cadence = {
        "event_count": len(all_events),
        "unique_authors": len(events_by_agent),
        "active_interval_count": len(thread_active),
        "classification": t_cls,
        "explanation": t_expl,
        "median_interval_s": t_med,
        "mean_interval_s": t_mean,
        "cv": t_cv,
    }

    return {
        "per_agent": per_agent,
        "ranked_agents": ranked_agents,
        "synchronized_threads": sync_threads,
        "thread_cadence": thread_cadence,
    }
