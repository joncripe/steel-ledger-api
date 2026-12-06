# ADR 0003: Sign in with Apple over a managed auth service

## Status
Accepted

## Context
The app needs auth with minimal account-management overhead. Options considered: Sign in with Apple (identity only, no password storage) and a managed service like Supabase Auth (which would also double as a hosted Postgres layer).

## Decision
Sign in with Apple for identity, verified once at sign-in. Backend mints its own short-lived access JWT plus a refresh token (Keychain on iOS, httpOnly cookie on web), refreshed silently, implemented via `vapor/jwt`.

## Consequences
No password storage, no reset flow, no third-party auth vendor dependency. Re-verifying Apple's identity token on every request was considered and rejected, it would mean re-triggering Apple's native sign-in flow constantly, which is a poor user experience. The self-issued JWT plus refresh token pattern is a small amount of additional code for a meaningfully better experience, and it's a standard, well-understood pattern rather than a shortcut. Trade-off: Postgres doesn't come "for free" with a managed auth+DB service like Supabase, so it's provisioned on RDS with Terraform instead. That's more to set up, but the database lives in the same AWS account and Terraform as the rest of the infra.
