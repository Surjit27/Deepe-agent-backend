# Documentation catch-up log

Daily doc pass for days without commits. Cross-repo dates should stay aligned with sibling `docs/CATCHUP_LOG.md` files.


## 2026-12-29

- `GET /health` on **4100** after pulling; confirm `env` matches `.env` (see [HEALTH.md](./HEALTH.md)).

## 2026-12-30

- `alembic current` must match head before enqueueing index jobs from Node.

## 2026-12-31

- Review [INTERNAL_API.md](./INTERNAL_API.md)—rotate `INTERNAL_API_KEY` in dev if it was shared over the break.

## 2027-01-01

- Skim [CONTRACTS.md](./CONTRACTS.md) when Node adds job fields; OpenAPI at `/docs` is the HTTP truth.

## 2027-01-02

- Complete [JAN_SMOKE.md](./JAN_SMOKE.md); tail structlog for `job_id` on a sample index POST.
