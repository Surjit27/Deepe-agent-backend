# Logging (Python worker)

Uses **structlog**-style JSON in production paths; stderr in local uvicorn.

| Goal | Action |
|------|--------|
| Trace one job | Match `job_id` / correlation fields in Node + Python output |
| Less noise | `LOG_LEVEL=warning` |
| Startup failures | Read uvicorn traceback before tailing job logs |

Avoid logging raw API keys even at debug level—Node should strip before calling worker.

Prefer one log line per job state transition in production paths.

Redact repository URLs that embed tokens before logging clone commands.

*Last updated: 2026-12-08*