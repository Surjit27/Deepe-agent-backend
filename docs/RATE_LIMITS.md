# Provider rate limits (decode)

LLM providers may throttle burst decode traffic. Node should backoff and surface friendly portal errors.

Log provider HTTP status separately from worker exceptions.

*Last updated: 2026-12-12*