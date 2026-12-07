# Internal API contracts

Source of truth for worker payloads: `app/contracts/` and live OpenAPI at http://localhost:4100/openapi.json.

Prefer **additive** JSON fields on existing job bodies—breaking renames require Node + worker deploy in the same window.

When Node adds fields:

1. Update Pydantic models and route handlers.
2. Bump contract comments in Node services that call `/v1/jobs/*`.
3. Refresh Frontend types only after Node exposes stable portal APIs (not raw internal shapes).

Contract doc changes follow the same `main` integration flow as code (`gh pr merge` optional).

After merge, pull **Python-backend** and restart uvicorn if OpenAPI changed.

Diff OpenAPI after contract edits: `curl -s localhost:4100/openapi.json | jq '.paths | keys'`.

Version breaking changes in commit messages so Node and worker deploy together.

Archive OpenAPI snapshots in release notes when shipping worker changes.

*Last updated: 2026-12-07*