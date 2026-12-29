# CLAUDE.md

## What this repo is

The REST API for **The Steel Ledger**: Python (FastAPI), SQLAlchemy and Postgres, shared by the web and iOS apps.

## Where the "why" lives

- Project scope, repo map and contracts: [`steel-ledger-infra/docs/scope.md`](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md)
- API decisions: [`docs/adr`](./docs/adr)
- Checks, comments and folder rules: [`steel-ledger-infra/docs/deterministic-checks.md`](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/deterministic-checks.md)
- Jira: project `TSL`, epic `TSL-40` (Web Portal MVP)

## Conventions

- Setup, branches and commits: [CONTRIBUTING.md](./.github/CONTRIBUTING.md)
- Docs here cover this repo only. For another repo, link to the [contract](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md#contracts) instead of describing its stack.
- SQLAlchemy for CRUD, raw SQL for the FitMatch query ([ADR 0008](./docs/adr/0008-python-fastapi.md)).
- Sign-in is Google first and runs through this API. Sign in with Apple comes with the iOS features ([ADR 0003](./docs/adr/0003-sign-in-with-apple.md)).
- There's no app code yet. Once there is, run Ruff, mypy, import-linter and the tests before committing.
- Each feature gets its own folder, `src/steel_ledger_api/features/<name>/`, holding its routes and models. Migrations share one history in `migrations/`.
- AWS resources are defined in `steel-ledger-infra`, not here.
- Public repo: never commit `.env` files, keys or tokens.
