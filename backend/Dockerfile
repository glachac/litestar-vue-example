# -----------------------------
# Builder image
# -----------------------------
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim AS builder

WORKDIR /app

# Copy dependency files first for better layer caching
COPY pyproject.toml uv.lock ./

# Create venv + install deps
RUN uv sync --frozen --no-dev

# Copy application source
COPY . .

# Install the project itself
RUN uv sync --frozen --no-dev

# -----------------------------
# Runtime image
# -----------------------------
FROM python:3.12-slim-bookworm

WORKDIR /app

# Copy app + virtualenv
COPY --from=builder /app /app

# Use the venv created by uv
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]