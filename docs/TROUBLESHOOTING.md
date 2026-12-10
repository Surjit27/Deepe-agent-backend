# Python backend troubleshooting

Internal FastAPI worker (port **4100**).

## Alembic / `ai` schema errors

1. Ensure Postgres is up from `backend/docker compose up -d postgres`.
2. `alembic upgrade head` from this repo—revisions create schema **`ai`** if missing.
3. `DATABASE_URL` should allow `search_path` or explicit `ai` usage per `app/config.py`.

## `401` on `/v1/jobs/*`

All internal routes require header:

```http
X-Internal-Key: <INTERNAL_API_KEY>
```

Match the value in Node `.env` and this repo’s `.env`.

## Health OK but jobs hang

1. Check `ai.index_jobs` row status in Postgres.
2. Confirm git clone credentials / repo URL in the job body from Node.
3. Mongo connection required for snapshot snippets—verify `MONGO_URI` matches the Node stack.

## Decode jobs fail with provider errors

1. Node must pass short-lived credentials in the job payload—keys are not stored in `ai`.
2. Confirm the provider name in the request matches `app/services/decode` expectations.
3. Raise log level with `LOG_LEVEL=debug` for request IDs shared with Node logs.

## `alembic current` behind `head`

```bash
alembic heads        # newest revision id
alembic current      # what DB has
alembic upgrade head
```

If `upgrade` fails mid-way, inspect `alembic_version` in schema **`ai`**—never drop `public` tables from the Node side.

## Mongo connection refused

1. `docker compose ps` from `backend/` — Mongo must be **healthy**.
2. Match `MONGO_URI` host (`mongo` in Compose vs `localhost` from host-run uvicorn).
3. Index jobs can still update Postgres while snapshot writes fail—check worker logs for `pymongo` errors.

## Uvicorn reload misses env changes

`.env` is read at process start—restart uvicorn after changing `INTERNAL_API_KEY` or `DATABASE_URL`. `--reload` only watches Python files, not dotenv.

## OpenAPI drift with Node

Regenerate or hand-sync types from http://localhost:4100/openapi.json when `app/contracts/` changes. See [SCHEMA_ARCHITECTURE.md](./SCHEMA_ARCHITECTURE.md) for identity fields.

## Related docs

- [PROJECT_AND_SCOPE.md](./PROJECT_AND_SCOPE.md)
- [../README.md](../README.md)

## Structured logs

Set `LOG_LEVEL=debug` when tracing a job id shared with Node. Default `info` is enough for daily dev.

## Health check passes but DB down

`/health` may be shallow—verify `DATABASE_URL` with `alembic current` when jobs fail instantly.

## Decode timeout while index works

Decode uses different timeouts and payload limits—check Node proxy timeout and provider rate limits separately.

## Disk full during index

Clear temp clone roots and Docker volumes; see [TEMP_CLONES.md](./TEMP_CLONES.md).

*Last updated: 2026-12-10*