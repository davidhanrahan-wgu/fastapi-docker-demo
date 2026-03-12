# fastapi-docker-demo

A minimal FastAPI service for managing Docker tips, containerized with Docker and backed by PostgreSQL.

## Project structure

```
src/
    app.py                  # FastAPI application factory
    config.py               # Pydantic Settings configuration
    schemas.py              # Pydantic request/response models
    endpoint/
        status.py           # GET /status
        tips.py             # GET /tips/random, POST /tips
    database/
        models.py           # SQLAlchemy models
        operations.py       # Database CRUD functions
        session.py          # Engine and session setup
tests/
    conftest.py             # Shared test fixtures
    endpoints/
        test_status.py
        test_tips.py
bin/
    seed.py                 # Database seeding script
data/
    tips.csv                # 30 Docker tips for initial seeding
alembic/
    env.py
    versions/               # Migration files (timestamp-prefixed)
```

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose
- [uv](https://docs.astral.sh/uv/) (for local development without Docker)

## Environment variables

Create a `.env` file in the project root. This file is git-ignored.

| Variable | Description | Example |
|---|---|---|
| `POSTGRES_USER` | PostgreSQL username | `postgres` |
| `POSTGRES_PASSWORD` | PostgreSQL password | `postgres` |
| `POSTGRES_DB` | PostgreSQL database name | `docker_tips` |
| `POSTGRES_HOST` | PostgreSQL host | `db` |
| `POSTGRES_PORT` | PostgreSQL port | `5432` |

The `DATABASE_URL` is built automatically from these variables.

Example `.env`:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=docker_tips
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

> **Note:** When running locally (outside Docker), change `POSTGRES_HOST` from `db` to `localhost`.

## Running with Docker

```bash
docker compose up --build
```

This starts four services in order:

1. **db** - PostgreSQL 17 database
2. **migrate** - Runs Alembic migrations
3. **seed** - Populates the database with 30 Docker tips from `data/tips.csv`
4. **app** - FastAPI server on http://localhost:8000

The `app` service mounts `./src` as a volume and runs uvicorn with `--reload`, so code changes are picked up automatically.

## API endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/status` | Health check |
| `GET` | `/tips/random` | Get a random Docker tip |
| `POST` | `/tips` | Create a new Docker tip |

API docs are available at http://localhost:8000/docs.

### Example requests

```bash
# Health check
curl http://localhost:8000/status

# Get a random tip
curl http://localhost:8000/tips/random

# Create a new tip
curl -X POST http://localhost:8000/tips \
  -H "Content-Type: application/json" \
  -d '{"title": "Use BuildKit", "content": "Set DOCKER_BUILDKIT=1 for faster builds."}'
```

## Local development (without Docker)

```bash
# Install all dependencies
uv sync --all-extras

# Run tests
uv run pytest tests/ -v

# Run linters
uv run ruff check src/ tests/
uv run mypy src/ tests/
uv run pylint src/ tests/

# Run pre-commit hooks
uv run pre-commit run --all-files

# Start the server (requires a running PostgreSQL instance)
uv run uvicorn src.app:app --reload
```

## Alembic migrations

```bash
# Create a new migration
uv run alembic revision --autogenerate -m "description"

# Apply migrations
uv run alembic upgrade head

# Rollback one step
uv run alembic downgrade -1
```

Migration files are prefixed with a Unix timestamp for consistent ordering.

## Useful Docker commands

```bash
# Start all services in the background
docker compose up -d --build

# Stop all services
docker compose down

# Stop all services and remove volumes (fresh start)
docker compose down -v

# View logs for a specific container
docker logs <container_name>

# Follow logs in real time
docker logs -f <container_name>

# Open a shell inside a running container
docker exec -it <container_name> bash

# Open a psql session in the database container
docker exec -it <container_name> psql -U postgres -d docker_tips

# Check container status and health
docker compose ps

# Restart a single service
docker compose restart <service_name>

# Rebuild and restart a single service
docker compose up -d --build <service_name>
```
