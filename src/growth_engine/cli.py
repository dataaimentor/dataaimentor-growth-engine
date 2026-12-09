from __future__ import annotations

import argparse
import json
from pathlib import Path
from .report import create_report, write_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze and coordinate Data AI Mentor growth operations.")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Create a growth report from normalized JSON metrics.")
    analyze.add_argument("--input", required=True, help="JSON file containing an array of post records.")
    analyze.add_argument("--out", default="reports", help="Output directory.")
    analyze.add_argument("--source", default="normalized_import", help="Metric source label.")

    orchestrate = sub.add_parser("orchestrate", help="Create an operations plan or dispatch a safe production workflow.")
    orchestrate.add_argument("--input", default="data/analytics/posts.json")
    orchestrate.add_argument("--action", choices=["plan", "guides_produce", "platform_preview"], default="plan")
    orchestrate.add_argument("--topic", default="")
    orchestrate.add_argument("--category", default="Data Engineering")
    orchestrate.add_argument("--pillar", choices=["Data Engineering", "AI Engineering"], default="Data Engineering")
    orchestrate.add_argument("--target-pages", type=int, default=20)
    orchestrate.add_argument("--out", default="reports")

    args = parser.parse_args()
    if args.command == "analyze":
        rows = json.loads(Path(args.input).read_text(encoding="utf-8"))
        if not isinstance(rows, list):
            raise SystemExit("Input must be a JSON array of post records.")
        report = create_report(rows, source=args.source)
        json_path, md_path = write_report(report, args.out)
        print(f"Analyzed {len(rows)} posts")
        print(f"JSON: {json_path}")
        print(f"Markdown: {md_path}")
    elif args.command == "orchestrate":
        from .orchestrator import build_operations_plan, dispatch_workflow, write_json
        rows = json.loads(Path(args.input).read_text(encoding="utf-8"))
        if not isinstance(rows, list):
            raise SystemExit("Input must be a JSON array of post records.")
        if args.action == "plan":
            result = build_operations_plan(rows)
            path = write_json(result, Path(args.out) / "operations_plan.json")
            print(f"Operations plan written: {path}")
        else:
            result = dispatch_workflow(
                args.action,
                topic=args.topic,
                category=args.category,
                pillar=args.pillar,
                target_pages=args.target_pages,
            )
            path = write_json(result, Path(args.out) / "last_dispatch.json")
            print(json.dumps(result, indent=2))
            print(f"Dispatch record written: {path}")


if __name__ == "__main__":
    main()
