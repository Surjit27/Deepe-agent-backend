# Internal API authentication

All job routes require `X-Internal-Key` (see `app/api/deps.py`). Never expose this key to browsers or commit real values.

Rotate keys with a coordinated Node `.env` + Python `.env` update.

*Last updated: 2026-12-26*