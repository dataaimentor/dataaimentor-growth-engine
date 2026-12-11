# 20-day Data AI Mentor growth operating plan

**Window:** 12 Dec 2026–1 Jan 2027 (IST)  
**Stretch target:** 5,000 followers for @dataaimentor.  
**Starting reference:** 43 followers on 11 Dec 2026.  
**Required net adds:** 4,957 (about 248/day). The target requires roughly 26.5% compounded daily growth from the reference baseline; it is an extreme stretch, not a forecast.

## System ownership (preserve all repositories)

| Repository | Keep active as | Publishing authority |
|---|---|---|
| `guides` | Canonical agentic educational Reel factory; hook/cover bandit; QA; ready buffer | Primary Reel publisher, subject to slot registry |
| `dataaimentor-content-platform` | Research, carousel/PDF production, technical QA, content registry, preview assets | Asset factory; publish only when assigned a registry slot |
| `instagram-reels-engine` | Distinct animated motion-graphic renderer and creative experiment | Renderer first; publish only when assigned a registry slot |
| `dataaimentor-growth-engine` | Metrics, experiment selection, slot registry, daily scorecard and cross-repo coordination | Never publishes |

No repository is to be deleted, archived, or stripped of its production capabilities. Workflows remain available. The control plane assigns *which output is eligible to publish*; it does not assume a successful GitHub run means an Instagram post exists.

## Immediate operating rules

1. Every candidate gets a stable `content_id`, account, format, topic, hook fingerprint, source set, producer repo, planned IST slot, and approval state.
2. A slot is unique per account and timestamp. Only one publisher may claim it. Retries must reuse the same `content_id` and be idempotent.
3. A successful render is not a successful publish. Record the Instagram media ID/permalink and publish timestamp as delivery proof.
4. No two posts within 24 hours should share the same core lesson, hook pattern, opening visual, or caption angle. Similarity is a reason to hold/rework, not silently publish.
5. All posts must pass factual/source QA, audio/caption checks, safe-area/logo checks, and a final package check.
6. Do not infer a best posting time from generic advice. Recompute from account-specific reach, watch time, saves, shares and follows by hour/day as data accrues.
7. Never log or commit Meta/Windsor tokens or raw audience-level data.

## 20-day execution

### Days 1–2: instrumentation and reliability
- Verify actual delivery for every scheduled workflow using Instagram media IDs/permalinks, not green Actions badges.
- Fix the Guides Windsor HTTP 400. Validate account selection, supported fields and date parameters against the current Windsor connector response. Keep Graph API/snapshot fallback, but mark the data source and freshness prominently.
- Reconcile the three repos' schedule and publisher paths against the registry. Do not change a live schedule until the replacement slot and rollback are clear.
- Establish a daily follower baseline and per-post 24h/48h/72h snapshots.

### Days 3–7: fast creative experiments
- Test 2–3 second opening hooks, clear audience/problem framing, visual proof in the first frame, and concise voiceover.
- Run one controlled variable per experiment; use matched topic difficulty and comparable duration.
- Prioritize formats/topics that produce saves, shares, profile visits and follows per 1,000 reach—not views alone.
- Add a direct follow CTA tied to a useful promised series; pin a clear “start here” post and best-performing educational explainer.
- Use comment prompts that invite real technical questions; reply promptly with substantive answers.

### Days 8–14: exploit winners
- Increase production of top quartile topics/hooks only after a minimum sample threshold.
- Turn high-save topics into sequenced carousels and follow-up Reels; avoid reposting the same explanation.
- Collaborate with relevant educators/communities where there is genuine audience fit. No engagement pods, fake followers, or automated spam.
- Refresh weak covers/hooks; retain a control variant to avoid overfitting.

### Days 15–20: scale validated formats
- Allocate the best production capacity to the highest follow-conversion concepts.
- Recut only when the opening/value delivery materially improves; do not flood the feed with near-duplicates.
- Review follower adds, profile visits, follows per reach, saves/share rate, non-follower reach, and post-level conversion daily.
- Publish a final retrospective with the strongest repeatable series and next 30-day plan.

## Daily scorecard

Track by account and post:
- Followers at start/end of day and net adds.
- Reach split by followers/non-followers; views and 3-second retention/skip rate.
- Average watch time and watch time as a fraction of duration.
- Saves, shares, comments, profile visits, follows attributed (when available).
- Saves/reach, shares/reach, follows/reach, profile visits/reach.
- Topic, hook family, first-frame treatment, duration, format, publish slot.
- Source freshness, QA status, workflow run URL, Instagram media ID/permalink.

## Decision thresholds

- Do not declare a winner from a single post. Use at least 3 comparable posts per creative arm where possible; mark low-sample conclusions as provisional.
- Rework hooks with consistently weak early retention even when reach is high.
- Repeat concepts with above-median saves/share rates and follow conversion after controlling for reach.
- If live analytics ingestion fails, show a stale-data warning and do not let stale snapshots silently drive new decisions.
- If a post has no verified media ID/permalink, flag delivery as unconfirmed and investigate before retrying.

## Current known blockers from the portfolio audit

- Guides Engagement Analyst received Windsor HTTP 400 and fell back to saved snapshots; the green workflow result is not proof that fresh Windsor data was used.
- Three repos have independent schedules and per-repo concurrency groups; these do not prevent cross-repo slot collisions.
- Content-platform daily workflows contain immediate Meta publishing steps; README defaults alone do not override workflow YAML.
- Animated Reels engine publishes via Release→Zapier and may optionally publish directly; verify only one path is enabled.
- Historical Actions success is not equivalent to Instagram delivery confirmation.

## Guardrails

This is an aggressive organic-growth sprint. Do not buy followers, automate likes/follows/comments, scrape private data, mislead viewers, or make unsupported claims. Paid promotion, if considered, requires a separate budget and explicit approval. No credentials or secret values belong in this repo.
