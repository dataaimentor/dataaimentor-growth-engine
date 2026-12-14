from __future__ import annotations

import math
from collections import defaultdict
from statistics import median
from typing import Any


def _number(row: dict[str, Any], key: str) -> float | None:
    value = row.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    number = float(value)
    return number if math.isfinite(number) else None


def enrich_post(row: dict[str, Any]) -> dict[str, Any]:
    item = dict(row)
    counts = [item.get(k) for k in ("likes", "comments", "saves", "shares")]
    if item.get("interactions") is None and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in counts):
        item["interactions"] = sum(counts)
    reach = _number(item, "reach")
    interactions = _number(item, "interactions")
    item["engagement_rate_by_reach"] = (
        round(interactions / reach * 100, 2) if reach and reach > 0 and interactions is not None else None
    )
    watch = _number(item, "avg_watch_seconds")
    duration = _number(item, "video_duration_seconds")
    item["watch_ratio"] = round(watch / duration, 3) if watch is not None and duration and duration > 0 else None
    return item


def analyze_posts(posts: list[dict[str, Any]]) -> dict[str, Any]:
    enriched = [enrich_post(p) for p in posts]
    metric_keys = ("views", "reach", "likes", "comments", "saves", "shares", "avg_watch_seconds", "skip_rate", "engagement_rate_by_reach")
    averages: dict[str, float | None] = {}
    for key in metric_keys:
        values = [_number(p, key) for p in enriched]
        clean = [v for v in values if v is not None]
        averages[key] = round(sum(clean) / len(clean), 2) if clean else None
    medians: dict[str, float | None] = {}
    for key in metric_keys:
        values = [_number(p, key) for p in enriched]
        clean = [v for v in values if v is not None]
        medians[key] = round(float(median(clean)), 2) if clean else None

    by_format: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for post in enriched:
        by_format[str(post.get("format", "unknown"))].append(post)

    format_summary = {}
    for fmt, rows in sorted(by_format.items()):
        format_summary[fmt] = {
            "posts": len(rows),
            "avg_views": _mean(rows, "views"),
            "avg_reach": _mean(rows, "reach"),
            "avg_saves": _mean(rows, "saves"),
            "avg_shares": _mean(rows, "shares"),
            "avg_watch_seconds": _mean(rows, "avg_watch_seconds"),
            "avg_skip_rate": _mean(rows, "skip_rate"),
        }

    valid_views = [p for p in enriched if _number(p, "views") is not None]
    top_posts = sorted(valid_views, key=lambda p: _number(p, "views") or 0, reverse=True)[:5]
    weak_retention = sorted(
        [p for p in enriched if _number(p, "skip_rate") is not None],
        key=lambda p: _number(p, "skip_rate") or 0,
        reverse=True,
    )[:5]

    return {
        "post_count": len(enriched),
        "averages": averages,
        "medians": medians,
        "by_format": format_summary,
        "top_posts": [_compact(p) for p in top_posts],
        "weak_retention_posts": [_compact(p) for p in weak_retention],
        "posts": enriched,
    }


def _mean(rows: list[dict[str, Any]], key: str) -> float | None:
    vals = [_number(r, key) for r in rows]
    vals = [v for v in vals if v is not None]
    return round(sum(vals) / len(vals), 2) if vals else None


def _compact(post: dict[str, Any]) -> dict[str, Any]:
    keys = ("post_id", "permalink", "published_at", "format", "topic", "views", "reach", "likes", "comments", "saves", "shares", "avg_watch_seconds", "skip_rate", "engagement_rate_by_reach", "watch_ratio")
    return {k: post.get(k) for k in keys if k in post}


def build_recommendations(analysis: dict[str, Any]) -> list[dict[str, str]]:
    avg = analysis["averages"]
    recs: list[dict[str, str]] = []
    skip = avg.get("skip_rate")
    watch = avg.get("avg_watch_seconds")
    saves = avg.get("saves")
    if skip is not None and skip >= 85:
        recs.append({
            "priority": "high",
            "finding": f"Average skip rate is {skip:.1f}%.",
            "experiment": "Test a concrete outcome/problem in the first 1–2 seconds against the current opening style.",
            "success_metric": "Lower skip rate and higher average watch time across a comparable set of Reels.",
        })
    if watch is not None and watch < 4:
        recs.append({
            "priority": "high",
            "finding": f"Average Reel watch time is {watch:.2f} seconds.",
            "experiment": "Create a tighter 15–25 second cut with one idea, visible progression, and a payoff before the CTA.",
            "success_metric": "Higher average watch time and watch ratio; compare similar-duration Reels.",
        })
    if saves is not None and saves < 3:
        recs.append({
            "priority": "medium",
            "finding": f"Average saves per post is {saves:.2f}.",
            "experiment": "Add a reusable artifact: checklist, code pattern, decision table, or concise implementation steps.",
            "success_metric": "More saves per 100 accounts reached.",
        })
    if not recs:
        recs.append({
            "priority": "medium",
            "finding": "The available metrics do not reveal a single dominant weakness.",
            "experiment": "Run a controlled two-week test changing only one variable (hook, length, or format).",
            "success_metric": "Compare median reach, saves per reach, shares per reach, and retention by cohort.",
        })
    recs.append({
        "priority": "low",
        "finding": "Current data may be incomplete or limited to a short reporting window.",
        "experiment": "Keep a consistent measurement window and annotate format, topic, publish slot, and creative variant.",
        "success_metric": "At least 10 comparable posts before treating a pattern as a durable finding.",
    })
    return recs
