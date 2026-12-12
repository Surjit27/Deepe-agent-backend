# Decode jobs

Short-lived LLM calls triggered by Node with inline context (no full repo clone). Provider choice travels in the job body; worker does not read portal API keys from `ai` tables.

On failure, return structured error JSON so Node can surface a portal-safe message.

Index and decode share internal auth—never expose `/v1/jobs/*` to the browser.

Decode latency should be tracked separately from index durations in dashboards.

Apply rate-limit guidance in RATE_LIMITS.md when users batch decode requests.

*Last updated: 2026-12-12*