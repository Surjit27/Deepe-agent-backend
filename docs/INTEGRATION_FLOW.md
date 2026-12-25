# Worker ↔ Node handoff

Node must send `INTERNAL_API_KEY` (header) matching Python `internal_api_key`. Job bodies mirror Pydantic models in `app/contracts/jobs.py`.

Return structured errors in JSON; Node maps them to portal-safe messages.

*Last updated: 2026-12-25*