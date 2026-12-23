# End-of-year smoke (Python worker)

1. `GET /health` includes `env`, `postgres_schema`, and `log_level`.
2. Internal `POST /jobs/index` with valid `X-Internal-Key` completes (stub graph).
3. Decode job logs `decode_provider_config` when provider keys are missing (stub still succeeds).
4. Confirm structlog context does not leak across requests (run two jobs back-to-back).

*Last updated: 2026-12-23*