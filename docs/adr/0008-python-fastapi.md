# ADR 0008: Python and FastAPI for the API

## Status
Accepted. Replaces the Swift stack (Vapor and Fluent) named in [ADR 0001](0001-fluent-vs-raw-sql.md) and [ADR 0003](0003-sign-in-with-apple.md).

## Context
Swift and Vapor were chosen when the iOS app came first, so the app and the API would share a language. The web portal now comes first ([ADR 0007](0007-web-first.md)), and no API code exists yet, so changing is cheap.

Options considered:

- **Swift (Vapor):** shares a language with the iOS app only, which comes last. It has a smaller server community.
- **TypeScript:** shares a language and tools with the web app, but is less common in platform work.
- **Go:** the compiler catches type errors and circular imports, but it needs more hand-written code for an API that is mostly CRUD.
- **Python:** widely used for both APIs and platform automation, but types are only checked by separate tools.

## Decision
- **Python with FastAPI.** Requests and responses are checked against typed models.
- **SQLAlchemy for CRUD and Alembic for migrations.** FitMatch stays raw SQL, for the reasons in ADR 0001.
- **Database access is sync.** Plain `def` routes run in FastAPI's thread pool, so a slow query doesn't block other requests. Async would add its own session rules and test setup, which isn't worth it for one team's traffic.
- **uv** pins the Python version and the packages.
- **Ruff** lints and formats, **mypy** checks types in strict mode, and **import-linter** stops features importing each other. All three run in CI, with a [shared check](https://github.com/mostlybirds/pebble/blob/main/docs/comments.md) for the [comment rule](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/deterministic-guardrails.md#comments), which Ruff can't check.

## Consequences
- The language is new to the project, so this repo needs its own lint and type checks.
- Types aren't checked when the code runs, except where data enters or leaves through FastAPI. The strict mypy check in CI has to stay required.
- Each request waiting on the database holds a thread. If that becomes the limit, async needs a new decision.
- FastAPI generates the OpenAPI file from the code. CI has to compare it with the committed copy, so the contract can't change unnoticed.
- No other repo has to change. The API still ships as a container image and answers over HTTPS, as the [contracts](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md#contracts) say.
