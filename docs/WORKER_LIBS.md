# Worker library modules (`app/lib`)

| Module | Role |
|--------|------|
| `http_errors.py` | `public_message()` for API-style errors |
| `pagination.py` | `clamp_limit` / `clamp_offset` |
| `rate_limit.py` | `is_retryable_http_status()` |
| `logging_extra.py` | `bind_job_context` / `clear_job_context` |

Job routes bind `job_id` and `index_run_id` into structlog context during index/decode.

*Last updated: 2026-12-22*