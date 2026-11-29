# Index job lifecycle (Python worker)

1. Node enqueues work (BullMQ or inline) with repo URL and correlation ids.
2. Worker writes/updates `ai.index_jobs` and streams progress callbacks to Node when configured.
3. Snippets and graph payloads land in Mongo; Postgres `public` rows are updated by Node after handoff.

Failed jobs stay in `ai.index_jobs` with error text—cross-check the matching `public.index_run` row. See [SCHEMA_ARCHITECTURE.md](./SCHEMA_ARCHITECTURE.md).

*Last updated: 2026-11-29*