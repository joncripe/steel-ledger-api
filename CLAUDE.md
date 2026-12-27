# CLAUDE.md

## What this repo is

The REST API for **The Steel Ledger**: Vapor (Swift), Fluent and Postgres, shared by the web and iOS apps.

## Where the "why" lives

- Project scope and repo map: [`steel-ledger-infra/docs/scope.md`](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md)
- API decisions: [`docs/adr`](./docs/adr)
- Hosting, network and database: [`steel-ledger-infra/docs/adr`](https://github.com/joncripe/steel-ledger-infra/tree/main/docs/adr)
- Jira: project `TSL`, epic `TSL-40` (Web Portal MVP)

## Conventions

- Setup, branches and commits: [CONTRIBUTING.md](./CONTRIBUTING.md)
- Fluent for CRUD, raw SQL for the FitMatch query ([ADR 0001](./docs/adr/0001-fluent-vs-raw-sql.md)).
- Sign-in is Google first and runs through this API. Sign in with Apple comes with the iOS features ([ADR 0003](./docs/adr/0003-sign-in-with-apple.md)).
- Lint with `swift-format lint --recursive Sources/ Tests/` before committing.
- AWS resources are defined in `steel-ledger-infra`, not here.
- Public repo: never commit `.env` files, keys or tokens.
- Pin GitHub Actions to a full commit SHA, with the version in a comment. Exception: the shared workflows in `steel-ledger-infra` are called from `main`.
