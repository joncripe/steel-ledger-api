# ADR 0003: Sign in with Apple over a managed auth service

## Status
Accepted for the iOS app. A Python library replaces `vapor/jwt` since [ADR 0008](0008-python-fastapi.md). Google sign-in comes first, with the web client. See the [project scope](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md).

## Context
The app needs auth with minimal account-management overhead. Options considered: Sign in with Apple (identity only, no password storage) and a managed service like Supabase Auth (which would also double as a hosted Postgres layer).

## Decision
Sign in with Apple for identity, verified once at sign-in. Backend mints its own short-lived access JWT plus a refresh token (Keychain on iOS, httpOnly cookie on web), refreshed silently, implemented via `vapor/jwt`.

## Consequences
No password storage, no reset flow, no third-party auth vendor dependency. Re-verifying Apple's identity token on every request was considered and rejected, it would mean re-triggering Apple's native sign-in flow constantly, which is a poor user experience. The self-issued JWT and refresh token are more code to maintain, but avoid repeat sign-in prompts. Trade-off: Postgres doesn't come "for free" with a managed auth+DB service like Supabase, so it's provisioned on RDS with Terraform instead. That's more to set up, but the database lives in the same AWS account and Terraform as the rest of the infra.
