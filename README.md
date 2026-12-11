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
- Recommendation-only operations plan.
- Allow-listed cross-repository workflow dispatch for production-buffer generation and preview-only content.
- GitHub Actions CI and manual Growth Control Center.
- Weekly report and machine-readable JSON output.
- Dashboard-ready reports/latest.json artifact.
- Publishing safety: no live publishing in this repository.

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python -m growth_engine.cli analyze --input examples/sample_metrics.json --out reports
growth-engine orchestrate --action plan
pytest
```

## Analytics input

Import normalized post-level records to data/analytics/posts.json. See schemas/post_metrics.schema.json and examples/sample_metrics.json.

Supported fields include post ID, permalink, publish timestamp, format, topic, reach, likes, comments, saves, shares, average watch time (seconds), video duration (seconds), and skip rate (0–100). Missing metrics remain absent; the engine does not invent values.

Windsor.ai or Meta exports should be mapped into this contract before analysis. Do not commit access tokens, personal data, or raw audience-level exports.

## GitHub Actions

- CI runs tests on pushes and pull requests.
- Weekly Growth Review runs every Monday at 03:30 UTC (09:00 IST) and uploads the report as an artifact.
- Manual Growth Control Center can create a plan, trigger the existing ten-agent Reel producer, or trigger preview-only content generation.
- Cross-repository dispatch requires `CROSS_REPO_GITHUB_TOKEN` with Actions read/write on only the two target repositories. The secret is optional for plan-only runs.

The weekly workflow analyzes the committed normalized dataset. A secure Windsor ingestion connector is a separate integration step; it must use repository secrets and must never log tokens.

## Dashboard

A lightweight static dashboard is available at `docs/index.html`. To publish it with GitHub Pages, open repository Settings → Pages, select `Deploy from a branch`, choose `main` and `/docs`, then save. The dashboard reads `data/analytics/posts.json` directly; it does not need a separate database or API key.

The current normalized import contains 37 recent posts (32 Reels and 5 carousels) from the connected Windsor.ai Instagram account. It is a dated snapshot, not a continuously refreshed feed. Replace it with fresh exports before treating the recommendations as current.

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

The first baseline was informed by account analytics reviewed on 9 Dec 2026. The available window was limited; it does not represent lifetime performance.

## Security

See SECURITY.md. Secrets belong in GitHub Actions Secrets, never in source code, commits, issues, or chat.


## GitHub portfolio documentation

A repository-by-repository technical reference and complete tracked-file inventory for all 11 `dataaimentor` repositories is maintained in [`docs/portfolio/README.md`](docs/portfolio/README.md). The audit documents architecture, models, data flow, schedules, publishing boundaries, known configuration conflicts, and follow-up priorities.
