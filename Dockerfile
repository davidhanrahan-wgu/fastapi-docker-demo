FROM python:3.14-slim AS base

RUN pip install --no-cache-dir uv

WORKDIR /app
ENV PYTHONPATH=/app

COPY pyproject.toml uv.lock ./

# --- Development stage ---
FROM base AS dev

RUN uv sync --frozen --all-extras

COPY alembic.ini ./
COPY alembic/ alembic/
COPY src/ src/
COPY bin/ bin/
COPY data/ data/

EXPOSE 8000

# --- Production stage ---
FROM base AS prod

RUN uv sync --frozen --no-dev

COPY alembic.ini ./
COPY alembic/ alembic/
COPY src/ src/
COPY bin/ bin/
COPY data/ data/

EXPOSE 8000
