# Holiday / low-traffic ops (worker)

The worker is optional when nobody triggers index/decode. To bring it back:

```bash
uvicorn app.main:app --reload --port 4100
```

Confirm `GET /health` before Node enqueues jobs.

*Last updated: 2026-12-24*