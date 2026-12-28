# CLAUDE.md

## What this repo is

The REST API for **The Steel Ledger**: Vapor (Swift), Fluent and Postgres, shared by the web and iOS apps.

## Where the "why" lives

- Project scope and repo map: [`steel-ledger-infra/docs/scope.md`](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md)
- API decisions: [`docs/adr`](./docs/adr)
- Hosting, network and database: [`steel-ledger-infra/docs/adr`](https://github.com/joncripe/steel-ledger-infra/tree/main/docs/adr)
- Checks, comments and folder rules: [`steel-ledger-infra/docs/deterministic-checks.md`](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/deterministic-checks.md)
- Jira: project `TSL`, epic `TSL-40` (Web Portal MVP)

## Conventions

- Setup, branches and commits: [CONTRIBUTING.md](./.github/CONTRIBUTING.md)
- Fluent for CRUD, raw SQL for the FitMatch query ([ADR 0001](./docs/adr/0001-fluent-vs-raw-sql.md)).
- Sign-in is Google first and runs through this API. Sign in with Apple comes with the iOS features ([ADR 0003](./docs/adr/0003-sign-in-with-apple.md)).
- There's no app code yet. Once there is, lint with `swift format lint --strict --recursive Sources/ Tests/` before committing.
- Each feature gets its own folder, `Sources/App/Features/<Name>/`, holding its routes, models and migrations.
- AWS resources are defined in `steel-ledger-infra`, not here.
- Public repo: never commit `.env` files, keys or tokens.
