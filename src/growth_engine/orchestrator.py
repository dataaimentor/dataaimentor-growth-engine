"""Safe cross-repository orchestration for Data AI Mentor.

This module dispatches production-only or preview-only workflows. It never
invokes any Instagram publishing workflow.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ALLOWED_TARGETS = {
    "guides_produce": {
        "repository": "dataaimentor/guides",
        "workflow": "produce.yml",
        "ref": "main",
        "mode": "production_buffer_only",
        "description": "Generate and QA Reels into the existing approved buffer; does not publish.",
    },
    "platform_preview": {
        "repository": "dataaimentor/dataaimentor-content-platform",
        "workflow": "content_generation.yml",
        "ref": "main",
        "mode": "preview_only",
        "description": "Generate Reel, carousel and guide previews; AUTO_PUBLISH is forced false.",
    },
}
BLOCKED_WORKFLOWS = {
    "publish.yml",
    "daily-reels.yml",
    "daily_reels.yml",
    "daily_carousels.yml",
    "daily-carousel.yml",
}


class DispatchError(RuntimeError):
    pass


def build_operations_plan(posts: list[dict[str, Any]]) -> dict[str, Any]:
    from .analytics import analyze_posts, build_recommendations

    analysis = analyze_posts(posts)
    reels = [p for p in analysis["posts"] if p.get("format") == "reel"]
    strongest = sorted(
        [p for p in reels if isinstance(p.get("views"), (int, float))],
        key=lambda p: p["views"],
        reverse=True,
    )[:3]
    weakest_retention = sorted(
        [p for p in reels if isinstance(p.get("skip_rate"), (int, float))],
        key=lambda p: p["skip_rate"],
        reverse=True,
    )[:3]
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "account": "dataaimentor",
        "mode": "recommendation_only",
        "publishing_enabled": False,
        "data_post_count": analysis["post_count"],
        "top_posts": [
            {"post_id": p.get("post_id"), "topic": p.get("topic"), "views": p.get("views"), "permalink": p.get("permalink")}
            for p in strongest
        ],
        "retention_watchlist": [
            {"post_id": p.get("post_id"), "topic": p.get("topic"), "skip_rate": p.get("skip_rate"), "avg_watch_seconds": p.get("avg_watch_seconds")}
            for p in weakest_retention
        ],
        "recommendations": build_recommendations(analysis),
        "next_action": {
            "safe_targets": ["guides_produce", "platform_preview"],
            "approval_required": True,
            "note": "Choose one production target manually. This plan does not schedule or publish content.",
        },
    }


def dispatch_workflow(
    action: str,
    token: str | None = None,
    topic: str = "",
    category: str = "Data Engineering",
    pillar: str = "Data Engineering",
    target_pages: int = 20,
) -> dict[str, Any]:
    if action not in ALLOWED_TARGETS:
        if action in BLOCKED_WORKFLOWS:
            raise DispatchError(f"Publishing workflow '{action}' is blocked by the growth orchestrator.")
        raise DispatchError(f"Unsupported action '{action}'. Allowed: {', '.join(ALLOWED_TARGETS)}")

    secret = (token or os.environ.get("CROSS_REPO_GITHUB_TOKEN", "")).strip()
    if not secret:
        raise DispatchError("CROSS_REPO_GITHUB_TOKEN is required for cross-repository workflow dispatch.")
    target = ALLOWED_TARGETS[action]
    inputs: dict[str, str] = {}
    if action == "guides_produce":
        inputs = {"count": "2"}
    elif action == "platform_preview":
        inputs = {
            "topic": topic.strip() or "Production data quality checks for AI-ready pipelines",
            "category": category,
            "pillar": pillar,
            "target_pages": str(max(5, min(int(target_pages), 40))),
        }

    url = (
        "https://api.github.com/repos/"
        f"{target['repository']}/actions/workflows/{target['workflow']}/dispatches"
    )
    body = json.dumps({"ref": target["ref"], "inputs": inputs}).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {secret}",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "dataaimentor-growth-engine",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            status = response.status
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1000]
        raise DispatchError(f"GitHub workflow dispatch failed ({exc.code}): {detail}") from exc
    except urllib.error.URLError as exc:
        raise DispatchError(f"GitHub workflow dispatch network error: {exc}") from exc

    return {
        "dispatched": status in (201, 204),
        "action": action,
        "repository": target["repository"],
        "workflow": target["workflow"],
        "ref": target["ref"],
        "mode": target["mode"],
        "description": target["description"],
        "inputs": inputs,
        "http_status": status,
        "dispatched_at": datetime.now(timezone.utc).isoformat(),
        "publishing_triggered": False,
    }


def write_json(data: dict[str, Any], path: str | Path) -> Path:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return destination
