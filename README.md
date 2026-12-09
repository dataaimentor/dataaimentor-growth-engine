# Data AI Mentor Growth Engine

A control plane for growing **@dataaimentor** using measurable content experiments, reusable production systems, and one safe publishing authority.

This repository is an orchestration and intelligence layer. It does **not** duplicate existing Reel/carousel renderers or independently publish from multiple repositories.

## Existing systems this engine coordinates

| Repository | Responsibility |
|---|---|
| [guides](https://github.com/dataaimentor/guides) | Agentic Reel production, approval buffer, scheduled publisher |
| [instagram-reels-engine](https://github.com/dataaimentor/instagram-reels-engine) | Animated Reel generation and optional direct publishing |
| [dataaimentor-content-platform](https://github.com/dataaimentor/dataaimentor-content-platform) | Modular content production, QA, content registry and approval queue |
| [dataainews_instagram_handle](https://github.com/dataaimentor/dataainews_instagram_handle) | Data AI News carousel workflow |

**Rule:** this engine owns growth analytics, experiment design, prioritization and reporting. Existing production repositories remain the source of truth for their own content queues. Do not turn on more than one publisher for the same Instagram slot.

## Included

- Normalized post-metrics contract for importing Meta/Windsor exports.
- Deterministic analytics: retention, engagement, saves/shares, outlier detection and content comparisons.
- Recommendation engine that produces testable hypotheses, not unsupported claims about the Instagram algorithm.
- Weekly report and machine-readable JSON output.
- GitHub Actions CI and scheduled reporting.
- Dashboard-ready reports/latest.json artifact.
- Publishing safety: no live publishing in this repository.

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m growth_engine.cli analyze --input examples/sample_metrics.json --out reports
pytest
```

## Analytics input

Import normalized post-level records to data/analytics/posts.json. See schemas/post_metrics.schema.json and examples/sample_metrics.json.

Supported fields include post ID, permalink, publish timestamp, format, topic, views, reach, likes, comments, saves, shares, average watch time (seconds), video duration (seconds), and skip rate (0–1 or 0–100). Missing metrics remain null; the engine does not invent values.

Windsor.ai or Meta exports should be mapped into this contract before analysis. Do not commit access tokens, personal data, or raw audience-level exports.

## GitHub Actions

- CI runs tests on pushes and pull requests.
- Weekly Growth Review runs every Monday at 03:30 UTC (09:00 IST) and uploads the report as an artifact.
- Manual workflow dispatch is available for ad-hoc analysis.

The workflow currently analyzes committed normalized metrics. A secure Windsor/Meta ingestion connector is a separate integration step; it must use repository secrets and must never log tokens.

## Publishing safety

This repository never posts to Instagram. Live publishing stays in the existing approved publishing workflow and remains gated by the account owner's explicit configuration. Before enabling any automated publisher, verify Meta app permissions, account identity, public media URL requirements, and exactly one active publisher per slot.

## Growth operating loop

1. Import verified post-level metrics.
2. Generate a report and identify outliers.
3. Convert recommendations into controlled experiments (one major variable at a time).
4. Send approved briefs to an existing production repository.
5. Keep the publisher single-owner and idempotent.
6. Measure the result after a consistent observation window.
7. Keep, revise, or retire the experiment based on evidence.

## Current baseline

The first baseline was informed by account analytics reviewed on 9 Dec 2026. The available window was limited; it does not represent lifetime performance. Replace normalized data with fresh exports before treating recommendations as current.

## Security

See SECURITY.md. Secrets belong in GitHub Actions Secrets, never in source code, commits, issues, or chat.


## Dashboard

A lightweight static dashboard is available at `docs/index.html`. To publish it with GitHub Pages, open repository Settings → Pages, select **Deploy from a branch**, choose `main` and `/docs`, then save. The dashboard reads `data/analytics/posts.json` directly; it does not need a separate database or API key.

The current normalized import contains 37 recent posts (32 Reels and 5 carousels) from the connected Windsor.ai Instagram account. It is a dated snapshot, not a continuously refreshed feed. The weekly workflow analyzes the committed dataset; automatic Windsor refresh requires a separately configured credentialed ingestion service.
