# TODO

## High Priority

- [ ] Add CI/CD pipeline (e.g. GitHub Actions) with at minimum lint + test on PR
- [ ] Add frontend code quality tooling (ESLint or Biome, Prettier)
- [ ] Add example tests for each package (backend, shared, frontend)
- [ ] Fix `packages/ui` phantom workspace — referenced in `pnpm-workspace.yaml` but does not exist; either create it or remove the entry
- [ ] Add Alembic migrations directory (`alembic/env.py` + initial migration) — `alembic.ini` exists but `alembic upgrade head` will fail without it

## Medium Priority

- [ ] Add full-stack `docker-compose` services for backend and frontend so `docker compose up` brings up the entire stack
- [ ] Add a `Makefile` or `justfile` with common commands (`make dev`, `make test`, `make lint`, `make migrate`)
- [ ] Lower Python requirement from `>=3.14` to `>=3.12` or `>=3.13` for broader compatibility (unless 3.14 features are specifically needed)

## Minor / Cleanup

- [ ] Fix dev port mismatch — `.vscode/launch.json` uses port 8001, `README.md` uses port 8000
- [ ] Remove or populate empty `scripts/init-db.sql` (add a comment explaining its purpose if keeping it)
