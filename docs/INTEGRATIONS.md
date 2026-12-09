# Integrations

## Windsor.ai / Meta analytics

The first release accepts normalized JSON. Map the available source fields to the schema in schemas/post_metrics.schema.json. Preserve source units and record the source name. Average watch time must be converted to seconds; skip rate must be expressed as a percentage from 0 to 100.

A direct Windsor connector is not activated in this first commit. Before adding one, verify connector action availability, query limits, pagination, account identifier, and date range. Never place credentials in code or workflow logs.

## Existing production repositories

- guides
- instagram-reels-engine
- dataaimentor-content-platform
- dataainews_instagram_handle

Future dispatch integrations should use repository-scoped GitHub tokens or GitHub App permissions, pinned workflow names, explicit content IDs, and idempotency keys. Never trigger two publishing workflows for the same slot.

## Instagram publishing

The Meta API publishing flow is documented in the existing content platform. This repository does not store Meta tokens and does not publish. Validate that a professional account, required permissions, token lifetime, and public HTTPS media hosting are configured before enabling a live publisher elsewhere.
