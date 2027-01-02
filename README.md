# Deepe · Python backend (Deepe-agent-backend)

FastAPI **internal** worker for **git indexing**, **static graph extraction**, and **LLM decode** (OpenAI / Gemini). It does **not** handle portal login or JWT — the [Node backend](https://github.com/Surjit27/Aazhi-js-backend) orchestrates jobs and persists the canonical portal graph.

**Project scope and three-repo layout:** [docs/PROJECT_AND_SCOPE.md](docs/PROJECT_AND_SCOPE.md)  
**Local dev issues:** [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)  
**Catch-up log:** [docs/CATCHUP_LOG.md](docs/CATCHUP_LOG.md)  
**Schema split:** [docs/SCHEMA_ARCHITECTURE.md](docs/SCHEMA_ARCHITECTURE.md)  
**Job lifecycle:** [docs/JOB_LIFECYCLE.md](docs/JOB_LIFECYCLE.md)  
**Contracts:** [docs/CONTRACTS.md](docs/CONTRACTS.md)  
**Logging:** [docs/LOGGING.md](docs/LOGGING.md)  
**Health:** [docs/HEALTH.md](docs/HEALTH.md)  
**Decode:** [docs/DECODE.md](docs/DECODE.md)  
**Indexing:** [docs/INDEXING.md](docs/INDEXING.md)  
**Health probes:** see [docs/HEALTH.md](docs/HEALTH.md) for CI checks  
**Observability:** [docs/OBSERVABILITY.md](docs/OBSERVABILITY.md)  
**Graph snapshots:** [docs/GRAPH_SNAPSHOTS.md](docs/GRAPH_SNAPSHOTS.md)  
**Temp clones:** [docs/TEMP_CLONES.md](docs/TEMP_CLONES.md)  
**Repo imports:** [docs/REPO_IMPORTS.md](docs/REPO_IMPORTS.md)  
**Rate limits:** [docs/RATE_LIMITS.md](docs/RATE_LIMITS.md)  
**Worker libs:** [docs/WORKER_LIBS.md](docs/WORKER_LIBS.md)  
**End-of-year smoke:** [docs/END_OF_YEAR_SMOKE.md](docs/END_OF_YEAR_SMOKE.md)  
**Holiday ops:** [docs/HOLIDAY_OPS.md](docs/HOLIDAY_OPS.md)  
**Internal API:** [docs/INTERNAL_API.md](docs/INTERNAL_API.md)  
**January smoke:** [docs/JAN_SMOKE.md](docs/JAN_SMOKE.md)  
**GitHub integration branch:** `main`.

## Layout

| Path | Purpose |
|------|---------|
| `app/` | FastAPI app, workers, indexers (stubs for now) |
| `app/contracts/` | **API contract** (Pydantic) shared with Node via HTTP JSON |
| `app/db/` | SQLAlchemy models in Postgres schema `ai` |
| `alembic/` | Migrations for schema `ai` only |
| `docs/SCHEMA_ARCHITECTURE.md` | How `public` vs `ai` vs `client_*` schemas fit together |

## Quick start

```bash
cd Python-backend
python3.11 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
# Postgres from backend/: docker compose up -d postgres mongo
alembic upgrade head
uvicorn app.main:app --reload --port 4100
```

- Health: http://localhost:4100/health  
- OpenAPI: http://localhost:4100/docs  

Call internal routes with header `X-Internal-Key: <INTERNAL_API_KEY>`.

## Docker

```bash
docker compose up --build
```

Runs on port **4100** and expects Postgres/Mongo/Redis from the Node stack:

```bash
cd ../backend && docker compose up -d postgres mongo redis
```

## Node integration (summary)

1. Node creates a backend row + `IndexRun` in **`public`** (Prisma).
2. BullMQ job `index-backend` → HTTP `POST /v1/jobs/index` to this service.
3. Python writes progress to **`ai.index_jobs`**, artifacts to **Mongo**, returns `GraphSnapshot` JSON.
4. Node merges snapshot into portal tables (future Prisma models) and updates UI.

See [docs/SCHEMA_ARCHITECTURE.md](docs/SCHEMA_ARCHITECTURE.md) for the full database split.
