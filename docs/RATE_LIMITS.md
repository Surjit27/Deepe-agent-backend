# Provider rate limits (decode)

LLM providers may throttle burst decode traffic. Node should backoff and surface friendly portal errors.

Log provider HTTP status separately from worker exceptions.

See `is_retryable_http_status` in [WORKER_LIBS.md](./WORKER_LIBS.md).

*Last updated: 2026-12-22*