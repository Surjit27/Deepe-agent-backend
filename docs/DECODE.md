# Decode jobs

Short-lived LLM calls triggered by Node with inline context (no full repo clone). Provider choice travels in the job body; worker does not read portal API keys from `ai` tables.

On failure, return structured error JSON so Node can surface a portal-safe message.

*Last updated: 2026-12-04*