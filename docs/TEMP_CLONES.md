# Temporary git clones

Indexing clones into a temp directory per job. Ensure adequate disk space on the worker host.

Clean stale dirs after failed jobs in dev to avoid inode exhaustion.

Shallow clones may miss history needed for blame—use full clone flags when testing import parsers.

*Last updated: 2026-12-11*