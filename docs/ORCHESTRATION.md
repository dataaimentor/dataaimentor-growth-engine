# Growth Control Center

## What it coordinates

The Growth Engine is the strategy/control plane. It reads the normalized analytics dataset, produces a recommendation-only operations plan, and can dispatch one of two allow-listed workflows:

| Action | Repository | Workflow | Behavior |
|---|---|---|---|
| `guides_produce` | `dataaimentor/guides` | `produce.yml` | Generates and QA-checks Reel packages into the existing ready buffer. It does not publish. |
| `platform_preview` | `dataaimentor/dataaimentor-content-platform` | `content_generation.yml` | Produces preview assets with `AUTO_PUBLISH=false`. |
| `plan` | this repository | local analytics | Creates a plan only; no cross-repository action. |

Publishing workflows are deliberately not allow-listed. In particular, the orchestrator does not dispatch `guides/publish.yml`, `daily_reels.yml`, `daily_carousels.yml`, or the animated Reel publisher.

## Configure cross-repository dispatch

Create a fine-grained GitHub token (or GitHub App installation token) with access only to:
- `dataaimentor/guides`: Actions read/write permission.
- `dataaimentor/dataaimentor-content-platform`: Actions read/write permission.

Add it as the Actions secret `CROSS_REPO_GITHUB_TOKEN` in this repository. Never commit or paste the token into chat. If the token is absent, the plan-only action continues to work; cross-repo dispatch fails closed.

## Run it

Repository → Actions → **Growth Control Center** → Run workflow.

- Choose `plan` for analytics and a strategy artifact.
- Choose `guides_produce` to ask the ten-agent Reel studio to fill its approved buffer.
- Choose `platform_preview` to run the content platform's preview-only generation workflow. Supply a topic if desired.

Every dispatch is manual, recorded as a JSON artifact, and does not itself publish to Instagram. The guides repository has its own separately configured scheduled publisher; the existing owner must review its publishing switch and slots before relying on the buffer workflow operationally.

## Current publishing risks found during repository inspection

- `guides` contains a scheduled publisher at 2:30 PM and 7:30 PM IST, gated by repository variable `AUTO_PUBLISH`.
- `instagram-reels-engine` has a daily 7:00 AM IST workflow that can publish when its switch is enabled.
- `dataaimentor-content-platform` has daily Reel and carousel workflows that generate with `AUTO_PUBLISH=true` and then drain a shared queue.
- Its committed queue snapshot includes a Meta OAuth token parse error (code 190) from an earlier run. This is evidence of a prior authentication failure, not proof of the current token state.

These workflows were inspected but not modified. Do not enable additional publishers until one owner and one calendar have been selected for each slot. The Growth Engine's control workflow intentionally avoids all publishing endpoints.
