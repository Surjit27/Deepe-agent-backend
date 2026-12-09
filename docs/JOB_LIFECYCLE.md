# Index job lifecycle (Python worker)

1. Node enqueues work (BullMQ or inline) with repo URL and correlation ids.
2. Worker writes/updates `ai.index_jobs` and streams progress callbacks to Node when configured.
3. Snippets and graph payloads land in Mongo; Postgres `public` rows are updated by Node after handoff.

**Decode** jobs follow the same handoff pattern but skip long-running git clones—Node supplies prompt context inline.

**Cancel:** Node should mark portal rows failed if the worker times out; stale `ai.index_jobs` with `running` after API restart may need manual status correction in dev.

Failed jobs stay in `ai.index_jobs` with error text—cross-check the matching `public.index_run` row. See [SCHEMA_ARCHITECTURE.md](./SCHEMA_ARCHITECTURE.md).

Log the worker `job_id` when parallel devs share one Postgres instance.

See [DECODE.md](./DECODE.md) for non-index job paths.

Snapshot phase failures may leave jobs `completed` in `ai` while graphs are empty—see GRAPH_SNAPSHOTS.md.

*Last updated: 2026-12-09*