from __future__ import annotations

import argparse
import json
from pathlib import Path
from .report import create_report, write_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze Data AI Mentor post metrics.")
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Create a growth report from normalized JSON metrics.")
    analyze.add_argument("--input", required=True, help="JSON file containing an array of post records.")
    analyze.add_argument("--out", default="reports", help="Output directory.")
    analyze.add_argument("--source", default="normalized_import", help="Metric source label.")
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


if __name__ == "__main__":
    main()
