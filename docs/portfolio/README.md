# Data AI Mentor GitHub Portfolio — Repository Reference

**Audit date:** 2026-12-12  
**Owner:** `dataaimentor`  
**Scope:** All 11 repositories visible to the connected GitHub account, default branch `main`.  
**Purpose:** Explain each repository's role, implementation, data flow, AI/model usage, schedules, publishing side effects, dependencies, operational risks and relationship to the rest of the portfolio.

> **Audit method and limits:** The Git tree was enumerated recursively for all non-empty repositories. The inventory covers 1,857 tracked files across 10 non-empty repositories; `dataainews-instagram-assets` is empty. Architecture documents, READMEs, workflow definitions, configuration and representative core source files were inspected. Generated binaries and every historical archive item were inventoried, not individually reverse-engineered. This is a portfolio-level technical reference, not a line-by-line security review of every source line. Runtime secrets, actual third-party account settings, Zapier task history and Instagram delivery receipts are not visible from repository source alone.

## 1. Portfolio at a glance

| Repository | Tracked files | Primary responsibility | Operational role |
|---|---:|---|---|
| [instagram_handle](https://github.com/dataaimentor/instagram_handle) | 49 | Sequential Data & AI course carousel production | Scheduled release → Zapier publishing |
| [instagram-reels-engine](https://github.com/dataaimentor/instagram-reels-engine) | 100 | Animated educational Reel rendering | Scheduled/manual Reel generation; Release → Zapier; optional Graph API |
| [guides](https://github.com/dataaimentor/guides) | 328 | Agentic Reel factory, approval buffer and publisher | Production + two scheduled publishing slots |
| [dataaimentor-content-platform](https://github.com/dataaimentor/dataaimentor-content-platform) | 1,233 | Modular research, multi-format generation, QA, queue and publisher | Three scheduled workflows currently configured to attempt immediate publishing |
| [dataaimentor-media](https://github.com/dataaimentor/dataaimentor-media) | 1 | Public media-host placeholder/documentation | No code workflow found |
| [dataainews_instagram_handle](https://github.com/dataaimentor/dataainews_instagram_handle) | 47 | RSS-grounded Data AI News Reel production | Two scheduled generation/review runs; no Instagram publishing |
| [interviewos](https://github.com/dataaimentor/interviewos) | 28 | Windows desktop workplace AI assistant | Development application; no publishing schedule |
| [dsa-streak](https://github.com/dataaimentor/dsa-streak) | 9 | Offline-first Android DSA streak app | APK build on push/manual dispatch |
| [dataainews-carousels](https://github.com/dataaimentor/dataainews-carousels) | 38 | Dated Data AI News carousel assets and brand logo | Asset/archive repository; no workflow found |
| [dataainews-instagram-assets](https://github.com/dataaimentor/dataainews-instagram-assets) | 0 | Intended asset repository | Empty Git repository |
| [dataaimentor-growth-engine](https://github.com/dataaimentor/dataaimentor-growth-engine) | 24 | Analytics, growth experiments, coordination/control plane | Weekly analytics and manual orchestration; no Instagram publisher |

The 1,857 tracked-file total includes generated output, source assets, archived media and state. The content platform and Guides contain particularly large archives/state collections, so file count is not a measure of code size.

## 2. Repository-by-repository reference

### 2.1 `instagram_handle` — sequential course carousel pipeline

**Purpose and audience:** Daily beginner-friendly Data & AI course carousels for `@dataaimentor`, following a curriculum rather than selecting breaking news.

**Main components**
- `.github/workflows/daily-instagram.yml`: scheduled generation and release.
- `cloud/generate_post.py`: Gemini model discovery/fallback, structured slide content generation and Pillow rendering.
- `curriculum.json`: course modules and lesson content.
- `history.json`: sequential progress and next lesson state.
- `config.json`: visual/slide/caption policy.
- `render_slides.py`, `render_slides.ps1`: rendering helpers.
- `slides/<date-topic>/`: generated slide images and specs.

**AI and rendering**
- Google Gemini REST API; default candidate order begins `gemini-3.8-flash`, `gemini-3.7-flash`, `gemini-3.5-flash`, with model discovery and fallback.
- Pillow renders 1080×1350 (4:5) slides.
- It is a single generation script, not a multi-agent architecture.

**Data flow:** curriculum + history → next lesson → Gemini structured JSON → slide rendering → commit slides/progress → GitHub Release → external Zapier trigger → Instagram for Business photo publishing.

**Schedule:** `daily-instagram.yml` cron `30 12 * * *` = 18:00 IST (Asia/Kolkata), followed by a random 0–90 minute delay in the workflow. The README describes 0–90 minutes; `config.json` says 0–150 minutes. Workflow is authoritative for the actual delay.

**Publishing boundary:** Workflow creates a GitHub Release intended to trigger Zapier. Actual Instagram publication must be confirmed in Zapier/Instagram receipts; repository release creation alone is not proof of publication.

**Risks / follow-up**
- README/config timing mismatch (0–90 vs 0–150 minutes).
- `config.json` contains a machine-specific Windows curriculum path; confirm it is unused or replace with repository-relative path.
- No source-grounded current-news research layer; curriculum-led evergreen content.
- Verify duplicate publishing protection and Zapier idempotency.

### 2.2 `instagram-reels-engine` — animated educational Reel renderer

**Purpose:** Generate branded 1080×1920 animated Reels with five scenes, voiceover and ambient audio.

**Main components**
- `src/generate.py`: topic selection, optional Gemini storyboard generation, validation, caption and post manifest.
- `src/synthesizer.py`: deterministic/procedural storyboard generation with six visual archetypes.
- `src/template.html`: animated HTML/CSS/SVG template.
- `src/render.py`: Playwright/Chromium rendering.
- `src/audio.py`: narration/audio assembly.
- `src/publish_instagram.py`: optional direct Meta Graph API publisher.
- `topics.json`, `history.json`: topic bank and sequential state.
- `.github/workflows/daily-reels.yml`: scheduled/manual pipeline.
- `.github/workflows/reel-template-validation.yml`: CI test + sample render smoke test.

**AI/models**
- Gemini API candidate list is configured in code, but Gemini generation is opt-in: `USE_GEMINI=true` is required. The scheduled workflow passes `GEMINI_API_KEY` but does not set `USE_GEMINI`; therefore the default scheduled path uses the procedural synthesizer unless the workflow/environment is changed.
- `edge-tts` provides neural narration; FFmpeg/imageio-ffmpeg encodes video and ambient audio.
- Playwright + Chromium renders motion graphics.

**Data flow:** next topic from topics/history → procedural synthesizer by default (or Gemini if explicitly enabled) → five-scene validation → render + narration → preview artifact → optional Release/Zapier publish and optional direct Graph API publish → archive/history update.

**Schedule:** daily `01:30 UTC` = 07:00 IST. Scheduled job is gated by repository variable `AUTO_PUBLISH == 'true'`. Manual dispatch exposes a `publish` boolean defaulting to false. Manual `publish=true` creates a Release; direct Graph API is separately gated by `DIRECT_IG_PUBLISH=true`.

**Recent verified maintenance:** PR #1 template redesign and PR #2 hook-first regex fix are merged. PR #2 final CI passed unit tests, render smoke test and artifact upload. This proves generation/validation, not live Instagram delivery.

**Risks / follow-up**
- README implies Gemini storyboard use, while code defaults to procedural generation unless `USE_GEMINI` is injected.
- Release → Zapier and direct Graph API must never both publish the same content.
- Schedule gate and direct-publish variables need a documented source-of-truth and delivery reconciliation.
- Topic bank is curated/evergreen; no live research source in this repository.

### 2.3 `guides` — ten-role agentic Reel factory

**Purpose:** The most mature Data AI Mentor educational Reel factory. It plans a curriculum, researches facts, creates scripts and hooks, renders videos, performs multi-layer QA, buffers approved Reels, then publishes from a separate workflow.

**Agent roles advertised by README:** Curriculum Architect, Topic Scout, Lesson Planner, Scriptwriter, Hook Specialist, Art Director, Video Producer, Video QA, Publisher and Supervisor. Supporting modules include research, copyright guard, engagement analysis, flow monitor, budget, memory, editor, events and LLM client. These are software roles/modules; do not count every helper module as an independent autonomous agent.

**Core modules**
- `agents/cli.py`, `agents/pipeline.py`: CLI and step orchestration.
- `agents/llm.py`: provider/model fallback, open-weight policy, response validation and token accounting.
- `agents/research.py`: source retrieval (Wikipedia, arXiv, Hacker News; Tavily when configured), source metadata, fact extraction.
- `agents/copyright_guard.py`: source/fact approval.
- `agents/curriculum_architect.py`, `topic_scout.py`, `lesson_planner.py`: curriculum and backlog.
- `scriptwriter.py`, `hook_specialist.py`, `art_director.py`, `design_agent.py`: creative production.
- `video_producer.py`, `engine/*`: voice, scene composition and rendering.
- `video_qa.py`: ffprobe/container, DOM layout, black/frozen frames, logo, OCR, loudness, Whisper transcript and vision QA.
- `publisher.py`: verifies release asset checksum/size and creates GitHub Release.
- `engagement.py`, `memory.py`, `flow_monitor.py`, `supervisor.py`: analytics, memory and operations.

**Models/providers:** Configured open-weight model chains across Groq, NVIDIA, Cloudflare, Mistral, SambaNova, Google Gemma, Z.ai, OpenRouter, OVH and GitHub Models. Missing credentials cause providers to be skipped. Exact model use is per-step fallback and runtime availability; config is not proof that every provider/model was called. Kokoro is the primary voice path; Whisper is used for transcript QA; optional image generation uses configured image providers.

**Workflows / schedule**
- Produce: 20:40 UTC = 02:10 IST daily; plans and renders into a ready buffer, max parallel two Reel jobs.
- Publish: 09:00 and 14:00 UTC = 14:30 and 19:30 IST daily; master-gated by `AUTO_PUBLISH=true`; manual dry-run defaults true.
- Engagement: 19:10 UTC = 00:40 IST daily.
- Curriculum: `00:11 UTC` on day 1 monthly = 05:41 IST.
- Monitor: every six hours and after produce/publish workflow completion.
- Recovery: bounded retry for publish/curriculum; production failures are not blindly rerun because that repeats model spend.
- Tests: every push/PR; offline unit tests plus full fake-model render smoke test.

**Data flow:** curriculum/backlog → research + copyright guard → script/hook/design → render → QA/revision loop → approved buffer → Publisher verifies artifact → GitHub Release → Zapier → Instagram. Engagement scores and shared memory inform subsequent production.

**Risks / follow-up**
- It is a publisher for `@dataaimentor`; coordinate it against other repositories before enabling any other publisher for the same slot.
- Research quality depends on source availability, query relevance and source dates; research is optional on failure, so a lesson may proceed with an empty research pack.
- Confirm real model usage from state/token logs and workflow logs, not the model registry alone.
- Ensure the current Windsor/Instagram metric field mapping remains compatible.

### 2.4 `dataaimentor-content-platform` — modular multi-format content OS

**Purpose:** Modular Python platform for research, content strategy, Reels, carousels and PDF guides, deterministic/AI QA, content registry, storage, queue, and Meta/Zapier publishing.

**Architecture**
- `src/content_platform/core/`: state, task/event management, orchestrator and end-to-end pipeline.
- `agents/`: ResearchAgent, ContentStrategyAgent, TechnicalQAAgent, ReliabilityAgent.
- `intelligence/`: curated topic discovery, deduplication, registry, planning and analytics.
- `models/`: inference gateway, router, provider adapters and health tracking.
- `generators/`: Reel, carousel, guide and caption specifications.
- `renderers/`: Playwright Reel/PDF and Pillow carousel renderers.
- `quality/`: deterministic, factual, media and AI QA.
- `publishing/`: queue, scheduler, locks, safety, Meta and Zapier adapters, history and monitor.
- `storage/`: content-addressed local storage, archive and optional R2.
- `schemas/`: contracts for content, tasks, research briefs and output formats.
- `data/`: registry, task records, memory and publication history.
- `scripts/`: pipeline CLI, scheduled publisher, health checks, research planner and webhook utilities.

**Agent count:** Four configurable platform agents (research, content strategy, technical QA, reliability), plus deterministic pipeline services and generators. Not a ten-agent system.

**Model configuration:** Provider-independent gateway supports mock, GitHub Models, Groq, OpenRouter and Ollama. Critical current configuration finding: `config/agent_config.json` aliases all enabled agents to `default_reasoning/default_qa/default_fast`, and `config/model_registry.json` maps these aliases to mock models. The scheduled workflows inspected do not inject the provider API credentials. Therefore the repository's committed default path is mock inference unless runtime configuration is supplied elsewhere. Do not assume that a provider being enabled in the registry means it is actually being used.

**Quality:** requires references, blocks unsupported performance claims, checks media dimensions/duration/audio, and uses QA thresholds (overall >7.5, technical ≥8, clarity/evidence ≥7). Configured `require_human_approval=false` and `auto_publish=true` in `config/settings.json`.

**Schedules observed in workflow source**
- `daily_reels.yml`: 02:30 UTC = 08:00 IST.
- `daily_carousels.yml`: 07:30 UTC = 13:00 IST.
- `daily_deep_reels.yml`: 13:30 UTC = 19:00 IST.
- `daily_research.yml`: manual only.
- `content_generation.yml`: manual preview only.
- `deploy-content-os.yml` and CI: deployment/test triggers.

**High-priority configuration/documentation conflict:** README and SECURITY.md describe `AUTO_PUBLISH=false` and human approval defaults. But `config/settings.json` currently has `auto_publish: true` and `require_human_approval: false`; all three daily production workflows explicitly set `AUTO_PUBLISH: "true"`, validate Meta credentials, and invoke `publish_scheduled.py --publish-generated-from-result`. These workflows are configured to attempt immediate publishing of QA-approved output, subject to valid secrets/provider configuration. This is materially different from preview-only/manual approval wording. No claim is made that credentials are currently valid or that a post was delivered.

**Additional risk:** `PUBLISH_PROVIDER` defaults to Meta in workflows, Zapier can be selected, and this platform is a separate publisher from Guides and the other account pipelines. A cross-repository slot registry is not yet enforced by all publishers.

### 2.5 `dataaimentor-media` — media hosting placeholder

Contains one tracked file, `README.md`, describing a public HTTPS media host for the content platform. No application code, storage configuration, workflow, or media objects were found in the recursive tree. Treat this as a placeholder/contract, not a functioning media-host implementation until a backing bucket/CDN and upload/read path are documented and tested.

### 2.6 `dataainews_instagram_handle` — source-grounded Data AI News Reels

**Purpose:** Generate one source-grounded Data/AI/Cloud news Reel per workflow run. Publishing is intentionally not connected.

**Core files**
- `config/sources.yaml`: RSS sources (OpenAI, Google Research, Hugging Face, AWS ML, Microsoft Azure).
- `config/topics.yaml`: topic keywords.
- `src/news_fetcher.py`: RSS retrieval and published date/source metadata.
- `src/news_ranker.py`: keyword scoring and URL deduplication.
- `src/script_generator.py`: Ollama/OpenAI-compatible model call with supplied title, summary and URL; deterministic fallback text if no local endpoint/key is configured.
- `src/voice_generator.py`: local Kokoro TTS.
- `src/reel_renderer.py`, `src/video_renderer.py`: graphics rendering path (some carousel-related modules are empty stubs).
- `src/review_agent.py`: ffprobe/FFmpeg/Pillow deterministic checks and optional vision-model review.
- `scripts/run_pipeline.py`: orchestration, up to three render/review attempts, fails closed on no story or QA rejection.
- `archive/`: scripts, sources, narration, captions, visuals and Reel outputs.

**Models:** Ollama local models; script chain Qwen2.5-VL 3B then Qwen2.5 3B. Vision review chain Qwen2.5-VL 3B, Qwen3-VL 2B, Gemma 3 4B, MiniCPM-V, Moondream 1.8B. Kokoro TTS. GitHub-hosted CPU runtime and model download/cache constraints apply.

**Schedule:** `generate-reels.yml` cron `30 3 * * *` and `30 15 * * *` = 09:00 and 21:00 IST. README says one reel/day at 09:00 IST, so README and workflow disagree. Workflow generates/reviews and uploads artifacts; it explicitly says no Instagram publishing.

**Carousel state:** `daily-carousel.yml` is manual package ingestion (10 JPEGs + caption, sources and manifest), not a scheduled research/render/publish pipeline. Several carousel source files and tests are zero-byte stubs; see inventory.

**Risks / follow-up**
- Update README to reflect two scheduled runs if intentional.
- Empty files include carousel pipeline/design/render modules, carousel test and a zero-byte logo JPEG; do not treat these as implemented.
- RSS ranker is simple keyword overlap; improve source diversity, freshness scoring and duplicate handling.
- Vision review is optional; deterministic technical QA is not factual verification.

### 2.7 `dataainews-carousels` — Data AI News carousel archive

Contains dated 10-slide JPEG packages for 2026-12-09, 2026-12-10 and 2026-12-11, captions, metadata and `brand/logo.png`. Root README is only a minimal placeholder. No code or workflow was found. This is an output/asset archive, not a carousel generation engine or publisher.

### 2.8 `dataainews-instagram-assets` — empty repository

The Git repository is empty (no commit/tree or tracked files). There is no README, asset, workflow or implementation to document. If this repo is intended to hold brand references, logos or source images, its purpose and ownership need to be established before use.

### 2.9 `dataaimentor-growth-engine` — analytics and orchestration control plane

**Purpose:** Analyze post-level metrics, produce testable growth hypotheses, coordinate safe production actions, and report outcomes. It is not a renderer or Instagram publisher.

**Core components**
- `src/growth_engine/analytics.py`: deterministic metrics, retention/engagement and comparisons.
- `orchestrator.py`: allow-listed cross-repo workflow dispatch and plan generation.
- `cli.py`, `report.py`: command-line analysis and reports.
- `config/publishing-slot-registry.json`: proposed cross-account slot/idempotency policy.
- `schemas/post_metrics.schema.json`: normalized metrics contract.
- `data/analytics/posts.json`: normalized post-level imported snapshot.
- `docs/`: operating model, orchestration, integrations and growth plans.
- `docs/index.html`: static dashboard.

**AI/models:** No LLM is required for the deterministic analytics path. The repository's role is metrics-driven decision support and workflow coordination, not agentic content writing.

**Schedules**
- Weekly Growth Review: Monday 03:30 UTC = 09:00 IST.
- Growth Control Center: manual dispatch with plan, Guides production, or content-platform preview actions.
- CI: pushes and pull requests.

**Data caveat:** README describes a 37-post normalized snapshot; prior imported analytics state and recent audit notes refer to a 50-post import. Verify current `data/analytics/posts.json` count and README before quoting metrics. Dataset is a snapshot, not a continuously refreshed Windsor feed.

**Safety:** No Instagram publisher here. Cross-repo dispatch requires a narrowly scoped `CROSS_REPO_GITHUB_TOKEN`. The slot registry is a policy artifact unless every production workflow consults/enforces it.

### 2.10 `interviewos` — Windows-first workplace AI assistant

**Purpose:** Desktop productivity assistant for technical help, debugging, meetings and work-session summaries.

**Architecture**
- React + TypeScript + Vite UI in `apps/web`.
- Tauri 2 desktop shell in `apps/desktop/src-tauri`.
- FastAPI service in `services/api/app/main.py`, with REST/WebSocket session endpoints and Gemini routing.
- Optional local faster-whisper CPU transcription.
- Optional Ollama local model mode.

**Models:** Gemini cloud provider by default; `.env.example` configures default `gemini-4-neon`, fallback `gemini-4-hydrogen`, deep `gemini-4-argon`, high thinking. Optional local `qwen2.5:7b`; optional Whisper `small` for transcription. These are configured model IDs, not proof of working access on the target Windows machine.

**Security/privacy:** microphone capture is consent-gated; Gemini credentials stay server-side; UI CORS is localhost/Tauri scoped. Current API session state is in process memory. README explicitly says development preview only.

**Known readiness gaps:** persistent session storage, authentication, usage metering, system-audio loopback, signed installer and real-device/model verification remain incomplete. Do not represent as production-ready.

### 2.11 `dsa-streak` — Android DSA practice tracker

**Purpose:** Offline-first Android starter app for daily DSA streak tracking and a revision queue.

**Implementation:** Kotlin `MainActivity`, Android Activity UI, SharedPreferences persistence, daily completion tracking, local problem/pattern list, reminder notification. Gradle Kotlin DSL build.

**AI/models:** None. This is not an AI app in its current implementation.

**Automation:** GitHub Actions builds a debug APK on pushes to main or manual workflow dispatch. No daily runtime or publishing schedule. README notes spaced repetition and home-screen widget are not implemented; not a Play Store release.

## 3. Cross-repository architecture and ownership

### Intended role separation
- **Growth Engine:** analytics, experiment design, prioritization and cross-repo coordination only.
- **Guides:** canonical agentic educational Reel factory and buffered publisher.
- **Content Platform:** modular multi-format research/generation/QA/publishing platform.
- **Animated Reels Engine:** specialized deterministic motion-graphics renderer and optional publishing integration.
- **Sequential Course (`instagram_handle`):** curriculum-based carousel publisher.
- **Data AI News:** separate news brand; RSS-grounded Reel generator and carousel asset archive.
- **InterviewOS / DSA Streak:** unrelated product applications.
- **Media / asset repositories:** storage or brand asset roles, but both need clearer operational documentation.

### Publishing collision risk — critical
The source currently contains multiple independent production/publishing clocks for `@dataaimentor`:
- Content Platform: 08:00, 13:00 and 19:00 IST daily; each daily workflow sets `AUTO_PUBLISH=true` and calls the immediate publish CLI.
- Guides: 14:30 and 19:30 IST daily; scheduled publisher is gated by `AUTO_PUBLISH=true`.
- Sequential course: 18:00 IST plus a random 0–90 minute delay; GitHub Release triggers Zapier.
- Animated Reels Engine: 07:00 IST schedule, but scheduled job is gated by `AUTO_PUBLISH=true`; manual publishing is also available.

These clocks may create up to multiple same-day posts and collisions. They are configured workflows, not evidence that every post is currently delivered. Actual behavior depends on repository variables/secrets, Zapier state, Meta credentials, workflow success and delivery receipts.

**Do not enable or alter publishers until a single account-level publishing authority and shared idempotent slot registry are enforced across every workflow.** Growth Engine's registry is not automatically enforced merely because the JSON file exists.

### Data and state boundaries
Each production repo currently maintains its own topic/curriculum state, history, archives, queues and publication records. Growth Engine imports normalized metrics separately. No single shared transaction/database currently coordinates all these stores. Concurrent commits/rebases and duplicate content/slot detection therefore need explicit cross-repo controls.

## 4. Priority findings and action plan

### P0 — Publishing safety
1. Reconcile the Content Platform docs with `config/settings.json` and daily workflow env: actual code has auto-publish enabled and no human approval required in settings.
2. Inventory actual GitHub variables/secrets and Zapier triggers per repo (not readable from repository source).
3. Select one active publisher per account/slot; disable duplicates only after owner approval. No production schedule was changed during this audit.
4. Make every publisher consult the shared slot registry and use stable content IDs, idempotency keys and delivery receipts.

### P1 — Correctness and truthfulness
1. Animated Reels Engine: decide whether Gemini should be enabled; current scheduled workflow does not set `USE_GEMINI=true`.
2. Data AI News: reconcile README's one/day statement with two daily workflow cron entries; distinguish technical QA from factual verification.
3. Sequential course: reconcile random delay documentation/config and remove machine-specific paths.
4. Content Platform: align mock model defaults, provider secrets, auto-publish settings and published README claims.
5. Growth Engine: align documented imported-post count with actual JSON dataset.

### P2 — Missing/placeholder work
1. Implement or remove zero-byte Data AI News carousel modules/tests and replace zero-byte logo asset.
2. Define the intended purpose of empty `dataainews-instagram-assets`.
3. Implement and document actual media hosting in `dataaimentor-media`, or rename it as a placeholder.
4. Complete InterviewOS production readiness and DSA app roadmap only if those products remain active priorities.

### P3 — Portfolio documentation and maintenance
1. Add per-repo architecture, data flow, model matrix, environment variables, workflow schedule, failure modes and runbooks.
2. Add an automatically generated file inventory on every default-branch change.
3. Add workflow-level smoke tests for each publisher and a portfolio-wide schedule collision test.
4. Maintain a single source-of-truth portfolio registry with owner, account, publisher, schedule, model providers and deployment status.

## 5. What this audit does and does not prove

**Verified from source:** repository existence, tracked-file counts, committed workflows and cron expressions, checked-in model/config defaults, code paths and README claims.

**Not verified from source:** whether secrets are present/valid, whether GitHub Actions variables are set, whether Zapier Zaps are enabled, which model was actually selected at runtime, whether scheduled workflows are currently enabled, whether Meta accepted a media container, or whether an Instagram post was published. Those require authenticated settings, run logs and delivery IDs/permalinks.


## 7. Complete tracked-file inventory

Every tracked path and byte size from the recursive `main` tree is listed in a repository-specific inventory. Binary media and generated artifacts are included by path/size; they were not individually decoded as part of this inventory.

- [instagram_handle](inventory/instagram_handle.md)
- [instagram-reels-engine](inventory/instagram-reels-engine.md)
- [guides](inventory/guides.md)
- [dataaimentor-content-platform](inventory/dataaimentor-content-platform.md)
- [dataaimentor-media](inventory/dataaimentor-media.md)
- [dataainews_instagram_handle](inventory/dataainews_instagram_handle.md)
- [interviewos](inventory/interviewos.md)
- [dsa-streak](inventory/dsa-streak.md)
- [dataainews-carousels](inventory/dataainews-carousels.md)
- [dataainews-instagram-assets](inventory/dataainews-instagram-assets.md)
- [dataaimentor-growth-engine](inventory/dataaimentor-growth-engine.md)

## 6. Repository links

- https://github.com/dataaimentor/instagram_handle
- https://github.com/dataaimentor/instagram-reels-engine
- https://github.com/dataaimentor/guides
- https://github.com/dataaimentor/dataaimentor-content-platform
- https://github.com/dataaimentor/dataaimentor-media
- https://github.com/dataaimentor/dataainews_instagram_handle
- https://github.com/dataaimentor/interviewos
- https://github.com/dataaimentor/dsa-streak
- https://github.com/dataaimentor/dataainews-carousels
- https://github.com/dataaimentor/dataainews-instagram-assets
- https://github.com/dataaimentor/dataaimentor-growth-engine
