# Health checks

| Endpoint | Meaning |
|----------|---------|
| `GET /health` | Process up (`version`, `env`, `log_level`, `postgres_schema` in JSON) |
| `GET /ready` | DB connectivity (when implemented) |

Node should probe **4100** before enqueueing index jobs in strict setups.

From Node Docker, use host `host.docker.internal` or service name if worker is containerized later.

Probe `/health` from CI before running integration tests against a fresh stack.

*Last updated: 2026-12-28*