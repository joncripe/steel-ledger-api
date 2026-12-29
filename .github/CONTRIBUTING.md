# Contributing

## Local setup
Install [uv](https://docs.astral.sh/uv/) and [Docker Desktop](https://www.docker.com/products/docker-desktop/). Then, in PowerShell:

```powershell
Copy-Item .env.example .env
uv run poe dev
```

The app runs at <http://127.0.0.1:8000>, with its endpoints listed at [/docs](http://127.0.0.1:8000/docs).

## Before pushing
```powershell
uv run poe format
uv run poe check
```

The tests need Postgres, which `uv run poe db` starts. They use their own database.

After changing a model, run `uv run alembic revision --autogenerate -m "add events"`. `poe dev` applies it.

## Branch naming
One branch per Jira ticket, named after the key (e.g. `TSL-1`). Small changes with no ticket use `type/short-description`, e.g. `fix/broken-link`.

## Commits
Ticket work is one commit with the key and a brief title: `TSL-123 Brief title`. Anything else gets a past-tense title and one commit per logical change. No body on either.

## Pull requests
- Fill out the PR template.
- `main` is protected, and CI must pass before merging.
- New architecturally significant decision? Add an ADR to [`docs/adr`](../docs/adr), don't only describe it in a PR.

## Review
Solo for now: self-review before merge. [CODEOWNERS](CODEOWNERS) requests review automatically once a second contributor joins.
