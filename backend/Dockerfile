FROM python:3.14 AS builder
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
RUN pip install uv==0.10.2
WORKDIR /app

# Copy workspace root files for dependency resolution
COPY uv.lock pyproject.toml /app/
COPY packages/shared /app/packages/shared

# Install deps without the project itself
RUN uv sync --frozen --no-install-project --package backend --no-install-workspace

# Copy service source
COPY backend /app/backend

# Install project (editable=false for production)
RUN uv sync --frozen --no-editable --package backend

FROM python:3.14-slim AS runner
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# tini for proper PID 1 signal handling (clean SIGTERM in Container Apps)
RUN apt-get update && apt-get install -y --no-install-recommends tini && rm -rf /var/lib/apt/lists/*

# Non-root user for security
RUN addgroup --system app && adduser --system --ingroup app app

COPY --from=builder /app /app
ENV PATH="/app/.venv/bin:$PATH"
EXPOSE 8001

USER app
ENTRYPOINT ["tini", "--"]
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8001"]
