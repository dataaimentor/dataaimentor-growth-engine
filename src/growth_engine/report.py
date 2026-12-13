from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from .analytics import analyze_posts, build_recommendations


def create_report(posts: list[dict], source: str = "normalized_import") -> dict:
    analysis = analyze_posts(posts)
    return {
        "report_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "account": "dataaimentor",
        "source": source,
        "measurement_note": "Recommendations are hypotheses. Compare similar content and consistent observation windows; do not infer causation from small samples.",
        "analysis": analysis,
        "recommendations": build_recommendations(analysis),
    }


def write_report(report: dict, out_dir: str | Path) -> tuple[Path, Path]:
    target = Path(out_dir)
    target.mkdir(parents=True, exist_ok=True)
    json_path = target / "latest.json"
    md_path = target / "latest.md"
    json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(report), encoding="utf-8")
    return json_path, md_path


def render_markdown(report: dict) -> str:
    a = report["analysis"]
    lines = [
        "# Data AI Mentor — Growth Review",
        "",
        f"- Generated: {report['generated_at']}",
        f"- Posts analyzed: {a['post_count']}",
        f"- Source: {report['source']}",
        "",
        "## Account-level averages",
        "",
        "| Metric | Average |",
        "|---|---:|",
    ]
    labels = {
        "views": "Views", "reach": "Reach", "likes": "Likes", "comments": "Comments",
        "saves": "Saves", "shares": "Shares", "avg_watch_seconds": "Average watch (s)",
        "skip_rate": "Skip rate (%)", "engagement_rate_by_reach": "Interactions / reach (%)",
    }
    for key, label in labels.items():
        value = a["averages"].get(key)
        lines.append(f"| {label} | {value if value is not None else 'N/A'} |")
    for key, label in (("views", "Median views"), ("reach", "Median reach")):
        value = a.get("medians", {}).get(key)
        lines.append(f"| {label} | {value if value is not None else 'N/A'} |")
    lines += ["", "## Highest-viewed posts", ""]
    for post in a["top_posts"]:
        lines.append(f"- **{post.get('topic') or post['post_id']}** — {post.get('views', 'N/A')} views; {post.get('permalink') or 'No permalink'}")
    lines += ["", "## Recommended experiments", ""]
    for rec in report["recommendations"]:
        lines += [f"### {rec['priority'].title()}: {rec['experiment']}", "", f"**Finding:** {rec['finding']}", "", f"**Measure:** {rec['success_metric']}", ""]
    lines += ["", f"> {report['measurement_note']}", ""]
    return "\n".join(lines)
