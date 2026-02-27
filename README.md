# Full Stack Monorepo Template

A full stack monorepo project template.

## Prerequisites

- Python >= 3.14
- [uv](https://docs.astral.sh/uv/) >= 0.9
- Node.js >= 22 + [pnpm](https://pnpm.io/)
- Docker & Docker Compose

## Environment Setup

```bash
# Install all Python workspace packages
uv sync --all-packages

# Install JS dependencies
pnpm install

# Copy environment file (edit as needed)
cp .env.example .env
```

## Local Database

### Start the database

```bash
# Start local Postgres database with Docker Compose
docker-compose up -d db
```

The `scripts/init-db.sql` script runs on first init.

Default credentials (configurable via `.env`):

- `POSTGRES_USER`: `backend`
- `POSTGRES_PASSWORD`: `backend_password`
- `POSTGRES_DB`: `backend_db`

### PgAdmin (optional)

```bash
# Start PgAdmin with Docker Compose
docker compose --profile tools up -d

# Stop PgAdmin
docker compose --profile tools down
```

PgAdmin is available at http://localhost:5050 (default login: `admin@full-stack-monorepo.local` / `admin`). The local database connection is pre-configured via `scripts/pgadmin-servers.json`.

### Run migrations

```bash
cd backend && uv run alembic upgrade head
```

### Stop the database

```bash
# Stop and preserve volumes
docker-compose down

# Stop and delete volumes -- all data is lost
docker-compose down -v
```

## Services

### Start backend

```bash
uv run --package backend uvicorn backend.main:app --reload --port 8000
```

### Start frontend

```bash
pnpm --filter frontend dev
```
