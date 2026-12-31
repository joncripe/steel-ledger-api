# steel-ledger-api

<img src=".github/crest.svg" alt="The Steel Ledger crest" align="right" width="110">

[![CI](https://img.shields.io/github/actions/workflow/status/joncripe/steel-ledger-api/ci.yml?branch=main&event=push&label=CI&labelColor=434f5e)](https://github.com/joncripe/steel-ledger-api/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fjoncripe.github.io%2Fsteel-ledger-api%2Fdata.json&query=%24.sections%5B0%5D.points%5B-1%3A%5D.value&suffix=%25&label=coverage&labelColor=434f5e&color=d4a72c)](https://joncripe.github.io/steel-ledger-api/)

The API for The Steel Ledger, a portal for an armored combat team. It remembers whose gauntlets you borrowed, even if you don't.

**Stack:** Python · FastAPI · SQLAlchemy · Alembic · Postgres · uv · Ruff · mypy · pytest · GitHub Actions

- [Run it locally](.github/CONTRIBUTING.md#local-setup)
- [What the project is and how the repos fit together](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md)
- [Full architecture diagram](https://github.com/joncripe/steel-ledger-infra#the-plan)
- [Decisions](docs/adr/)
- [Metrics](https://joncripe.github.io/steel-ledger-api/)

## The plan

```mermaid
graph LR
    Web[Web app] -->|REST| API[Steel Ledger API]
    App[iOS app] -->|REST| API
    API --> DB[(Postgres)]
    API --> Google[Google sign-in]

    classDef web fill:#3178c6,stroke:#c9a24b,stroke-width:2px,color:#fff
    classDef ios fill:#f05138,stroke:#c9a24b,stroke-width:2px,color:#2b1d0e
    classDef api fill:#238636,stroke:#c9a24b,stroke-width:2px,color:#fff
    classDef data fill:#d4a72c,stroke:#7a5a1e,stroke-width:2px,color:#2b1d0e
    classDef other fill:#f1e3c0,stroke:#8a6a35,stroke-width:2px,color:#2b1d0e
    class Web web
    class App ios
    class API api
    class DB data
    class Google other
    linkStyle default stroke:#a67c33,stroke-width:2px
```

Built so far: a container that connects to Postgres, its first migration, and the checks every PR runs. The API is hosted in dev on ECS Fargate, and features are next.

## How changes ship

PR → checks → merge to main → dev migrates and deploys → smoke test → click to promote stage / prod

PR checks: `Ruff` · `mypy` · `import-linter` · `pytest` · `comments`

## Built with AI

I build this with Claude Code as a coding assistant. I make the design decisions, review the changes, and own the result. The reasoning is in the [decision records](docs/adr/).
