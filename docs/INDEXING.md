# Indexing pipeline (worker)

1. Clone or fetch Git source per job parameters.
2. Parse tree into graph structures; persist snippets to Mongo.
3. Report status to `ai.index_jobs`; Node mirrors summary in `public`.

Large repos: watch disk under temp clone directories during local dev.

Cancel long index jobs from Node when users navigate away—worker may still finish unless you add abort signals.

Pin Python dependency versions when reproducing index output for support tickets.

*Last updated: 2026-12-07*