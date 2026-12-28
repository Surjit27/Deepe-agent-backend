# January smoke (worker)

1. `GET /health` shows `ok`, `env`, `log_level`.
2. Smoke `POST /jobs/index` with dev internal key (see [INTERNAL_API.md](./INTERNAL_API.md)).
3. Review structlog output for `job_id` context on index jobs.

*Last updated: 2026-12-28*