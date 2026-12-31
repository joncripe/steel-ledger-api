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
npx "github:mostlybirds/pebble#d7642baa3a7bf4d3fb253dbff7d24a8943812b0e" rules
```

The last one checks comments, the branch name and commit titles, and needs Node.js 24 or newer. Keep its commit the same as the one in `pebble.yml`.

The tests need Postgres, which `uv run poe db` starts. They use their own database.

After changing a model, run `uv run alembic revision --autogenerate -m "add events"`. `poe dev` applies it.

## Deploys
Merging to `main` deploys to [dev](https://api.dev.steelledger.app/hello-there). For anything else, use Actions → CI → Run workflow. `dev` accepts any branch, but `stage` and `prod` only accept `main`, and only a commit that dev has already built.

A deploy migrates the database first, while the old version is still running. So each migration has to work with the version before it. Don't deploy a branch with an unmerged migration to dev, because every deploy from `main` then fails until that migration is merged.

To roll back, revert the code on `main`, but keep its models and migrations. The database has already run them, so the checks or the next deploy fail without them. If the new version doesn't start, ECS goes back to the old one by itself.

## Branch naming
One branch per Jira ticket, named after the key (e.g. `TSL-1`). Small changes with no ticket use `type/short-description`, e.g. `fix/broken-link`.

## Commits
Ticket work is one commit with the key and a brief title: `TSL-123 Brief title`. Anything else gets a past-tense title and one commit per logical change. No body on either.

## Pull requests
- Fill out the PR template.
- Start the description with "In this PR I:" and a short list. `pebble / check` looks at that, the branch name, the commit titles and the comments in Terraform, Python and YAML files.
- `main` is protected, and CI must pass before merging.
- New architecturally significant decision? Add an ADR to [`docs/adr`](../docs/adr), don't only describe it in a PR.

## Review
Solo for now: self-review before merge. [CODEOWNERS](CODEOWNERS) requests review automatically once a second contributor joins.
