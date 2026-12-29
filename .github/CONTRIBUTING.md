# Contributing

## Local setup
There's no app to run yet. To start the local Postgres:

```
docker compose up -d
```

## Branch naming
One branch per Jira ticket, named after the key (e.g. `TSL-1`). Small changes with no ticket use `type/short-description`, e.g. `fix/broken-link`.

## Commits
Past-tense title, no body. Work on a ticket starts with its key: `TSL-123 Past-tense summary`. Split a PR into one commit per logical change.

## Pull requests
- Fill out the PR template.
- `main` is protected, so every change goes through a PR.
- New architecturally significant decision? Add an ADR to [`docs/adr`](../docs/adr), don't only describe it in a PR.

## Review
Solo for now: self-review before merge. [CODEOWNERS](CODEOWNERS) requests review automatically once a second contributor joins.
