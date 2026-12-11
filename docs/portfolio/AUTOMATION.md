# Automated portfolio audit

Workflow: `.github/workflows/portfolio-documentation.yml`  
Scanner: `scripts/portfolio_documentation.py`

## Schedule

Tuesday and Friday at 03:30 UTC (09:00 India Standard Time), plus manual dispatch.

## Required repository Actions secrets

- `GH_PORTFOLIO_TOKEN`: GitHub token with read access to repository metadata, source contents, commits and pull requests across all `dataaimentor` repositories. The workflow does not use this token to write to portfolio repositories.
- `OPENAI_API_KEY`: API key for code-aware documentation synthesis.

Optional Actions variable: `OPENAI_MODEL` (defaults to `gpt-6`). The workflow's built-in `GITHUB_TOKEN` is used to commit documentation only to `dataaimentor-growth-engine`.

## What it inspects

- Full Git tree, paths, types and sizes (including binary assets).
- Eligible text source files, application code, configuration, tests, workflows, build and deployment files.
- Repository metadata, language statistics, up to 100 recent commits, up to 100 pull requests, PR changed-file lists and PR commits.
- Cross-file architecture, runtime/data flows, configuration, dependencies, integrations, CI/CD, operational instructions, security considerations and known gaps, synthesized from source evidence.

Large files, binary file bodies, secret-like filenames and generated/vendor directories are excluded from model input. Secret-like strings are redacted. Binary paths remain visible in the inventory. History is bounded to the latest 100 commits and 100 PRs per repository. API failures and truncated source are reported. The process cannot verify external credentials or prove that third-party integrations or production publishing succeeded.

## Safety

The audit is read-only across the other repositories. It does not push documentation into them, merge pull requests, alter publishing schedules, or trigger Instagram publishing. Only generated Markdown under `docs/portfolio/` is committed here.