FROM ghcr.io/astral-sh/uv:0.14.0 AS uv

FROM python:3.14.11-slim AS build
COPY --from=uv /uv /bin/
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
WORKDIR /app
COPY .python-version pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project
COPY src src
RUN uv sync --locked --no-dev --no-editable

FROM python:3.14.11-slim
RUN useradd --system --uid 10001 api
WORKDIR /app
ADD --chmod=644 https://truststore.pki.rds.amazonaws.com/global/global-bundle.pem rds-global-bundle.pem
COPY --from=build /app/.venv .venv
COPY alembic.ini ./
COPY migrations migrations
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1
USER api
EXPOSE 8000
CMD ["uvicorn", "steel_ledger_api.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-server-header"]
