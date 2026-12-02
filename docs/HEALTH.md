# Health checks

| Endpoint | Meaning |
|----------|---------|
| `GET /health` | Process up |
| `GET /ready` | DB connectivity (when implemented) |

Node should probe **4100** before enqueueing index jobs in strict setups.

*Last updated: 2026-12-03*