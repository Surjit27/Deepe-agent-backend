# Observability (worker)

Correlate logs with Node using job id and request id fields when present. No separate metrics server in dev—use log volume and Postgres `ai.index_jobs` status.

For production, front with your platform collector; keep PII out of debug lines.

Tag logs with tenant id when Node passes it in the job body for multi-tenant dev.

Tag decode logs with provider name for throttle diagnosis.

Use `bind_job_context` / `clear_job_context` from [WORKER_LIBS.md](./WORKER_LIBS.md) around job handlers.

*Last updated: 2026-12-22*