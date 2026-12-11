# December 2026 Growth Sprint: 5,000-Follower Stretch Goal

**Window:** 12–31 December 2026 (19 execution days after the baseline date)  
**Primary account:** @dataaimentor  
**Supporting account:** @dataainews  
**Stretch target:** 5,000 followers on @dataaimentor by 31 December  
**Baseline:** 43 followers on @dataaimentor and 7 on @dataainews, as returned by Windsor.ai for 11 December 2026.

This is a stretch target, not a forecast. It requires +4,957 net followers in 19 days (about 261 per day). The operating goal is to maximize qualified reach, profile visits, follows per reach, saves and shares without buying followers, engagement pods, spam, or misleading claims.

## What the current evidence says

- The Batch-vs-Streaming Reel (7 Dec) reached 604 accounts, recorded 698 views, 10 saves and 3 shares.
- The Raw-CSV Reel (10 Dec) reached 253 accounts, recorded 292 views, 8 saves and 3 shares.
- A Data Modelling Reel reached 210 accounts and generated 6 comments, 6 saves and 3 shares.
- Recent Data AI News carousels returned very low initial reach (single digits to low teens in the available snapshot); do not infer long-term performance from such a short observation window.
- Many recent Reels repeat generic “master the topic” captions and identical key takeaways. Replace template repetition with concrete, topic-specific explanations, real code, diagrams, trade-offs and outcomes.
- The two best observed Reel examples were posted around 15:40 IST and 21:08 IST. This is only a small sample, not proof of a best-time rule.

## Positioning

**Promise:** Practical Data Engineering + AI Engineering for people who build production systems.

Prioritize:
1. Production incidents and debugging (Spark, Airflow, Kafka, warehouses, orchestration).
2. Concrete implementation patterns (SQL, Python, dbt, CDC, vector search, RAG evaluation).
3. Agentic AI engineering (tool calling, memory, evals, guardrails, observability).
4. Career/interview explainers only when they contain a reusable artifact or a strong point of view.

Every post must teach one useful thing. Avoid generic AI news summaries on the primary account; route news roundups to @dataainews and cross-promote only the strongest stories.

## Publishing cadence for 13–31 December

- **Two Reels per day** on @dataaimentor as a controlled sprint: one practical Data Engineering demo and one AI/Agent engineering explainer. Keep most cuts 15–30 seconds, with one idea and one payoff.
- **Three carousels per week** on @dataaimentor. Each must be a genuinely saveable reference: architecture diagram, checklist, SQL pattern, comparison table, or debugging playbook.
- **Stories daily:** poll, quiz, behind-the-scenes build, repost of the day's strongest post, and a direct question. Use story replies to identify future topics.
- **@dataainews:** one high-quality source-checked news carousel on days with meaningful developments; no filler posts to meet a quota. Add a clear route to @dataaimentor when the story has an engineering tutorial follow-up.
- Test two posting windows (approximately 13:00 and 20:30 IST) and compare like-for-like cohorts. Do not declare a winning time from one or two posts.
- No duplicate posts, caption templates, fake urgency, engagement bait, or hashtags unrelated to the content.

## Reel creative standard

1. **0–1.5s:** Lead with a concrete failure, surprising result, or strong engineering claim. Put the hook on-screen immediately.
2. **1.5–5s:** Show the actual code, query, architecture, log, metric or before/after.
3. **5–20s:** Explain the mechanism in short, fast visual beats. Remove throat-clearing intros.
4. **Final beat:** Give one useful takeaway and one specific CTA (save the checklist, comment with the workload, share with a teammate, or follow for the next implementation).
5. Captions must add context rather than transcribe the video. Cite primary documentation for technical claims.

Example hooks to test:
- “Your Kafka consumer is ‘healthy’—but your data is already late.”
- “This SQL query scans 900 GB for a 10-row dashboard. Fix it like this.”
- “RAG retrieval is not your only failure mode. Measure faithfulness too.”
- “Your AI agent can call tools. Can it recover when the tool lies?”
- “Stop retrying this Airflow task. The real bug is upstream.”

## Distribution and community loop

- Spend 20–30 minutes daily leaving thoughtful, technically useful comments on relevant creator, cloud, database and engineering discussions. No copy-paste comments or mass following.
- Reply to every genuine comment with an answer or a useful follow-up question.
- Turn recurring questions into follow-up Reels and carousel slides.
- Invite relevant educators/builders to collaborate when there is a real shared topic; use Instagram Collab posts only when the collaborator agrees.
- Pin the three strongest profile posts: a practical Data Engineering demo, an AI Engineering explainer, and a clear “start here” roadmap.
- Improve the bio so the audience, value promise and follow reason are immediately obvious. Do not change account security or credentials as part of this sprint.

## Daily scorecard

Record per account and per post:
- Follower count and net follows (lifetime follower count is a point-in-time metric).
- Reach, views, profile visits, follows attributed to content when available.
- Saves per 100 reach, shares per 100 reach, comments per 100 reach.
- Reel average watch time and skip rate; compare similar durations.
- Topic, format, hook variant, CTA, publish time and content ID.

**Decision rules:**
- Replicate a topic/hook only after multiple posts show a consistent lift in median reach and saves/shares per reach.
- If skip rate is high, test the first 1–2 seconds before changing the whole topic.
- If reach is high but follows are weak, improve profile promise and the post-to-profile CTA.
- If saves/shares are weak, replace generic tips with a reusable artifact or a specific, opinionated insight.
- Evaluate new posts after a consistent 24-hour and 72-hour window; do not compare a 30-minute post to a week-old post.

## Operating and approval rules

- This growth engine owns analysis, experiment design and reporting. Existing production repositories remain the source of truth for rendering and scheduling.
- Maintain exactly one active publisher for each account/time slot. Do not dispatch two publishing workflows for the same content.
- Open PRs for auditable code/data changes. Merge low-risk changes only after reviewing the diff and confirming relevant checks pass. Never blanket-approve unknown code, dependency changes, secrets changes, destructive actions, or changes that enable unattended public publishing.
- A PR created under the repository owner's identity may not be eligible for GitHub's self-approval rules. In that case, use verified checks and an explicit merge policy rather than pretending an approval was recorded.
- Never store Windsor, Meta or GitHub credentials in source files, logs, issues or reports.
- Public Instagram posts and comment actions require the exact content/action to be shown and explicitly confirmed before the write action.

## Daily operating loop

1. Pull fresh organic analytics for both connected Instagram accounts.
2. Update the normalized primary-account dataset and record the data window/source.
3. Run the growth report and inspect top/bottom performers, retention, saves and shares.
4. Prepare the next day's two Reel briefs and any carousel/news brief.
5. Route production briefs to the existing content/Reel repositories; preserve their approval and single-publisher controls.
6. Review PRs and CI, merge only verified low-risk changes, and report blockers.
7. At the end of the day, record follower delta and the experiment decision.

## Dependencies and known gaps

- The ChatGPT Windsor.ai connection is available for live reads, but that connection does not automatically grant GitHub Actions a Windsor credential. Automated repository-side ingestion needs a supported Windsor API credential/endpoint configured as a GitHub secret.
- The connected Instagram API does not provide audience demographic fields in the current available response.
- The last imported post dataset is an Instagram snapshot; it is not a continuously updating feed.
- Publishing APIs require public media URLs and publish immediately; they do not provide a safe generic “schedule this later” operation through the connected action.

## Definition of success

Primary: verified net follower growth on @dataaimentor.  
Leading indicators: non-follower reach, profile visits, follows per reach, saves/reach, shares/reach, Reel retention.  
Quality guardrails: no fake followers, no spam, no unsupported technical/news claims, no duplicate publishing, and no credentials in Git.
