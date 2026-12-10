# Graph snapshots (Mongo)

Indexing writes snippet and graph payloads for Node to expose on portal APIs. Postgres `ai` holds job state; Mongo holds larger blobs.

If explorer is empty but jobs succeed, check Mongo connectivity and snapshot write errors in worker logs.

Large snapshots may require tuning Mongo pool sizes on the worker.

*Last updated: 2026-12-10*