# ADR 0001: Fluent for CRUD, raw SQL for FitMatch

## Status
Accepted. SQLAlchemy replaces Fluent since [ADR 0008](0008-python-fastapi.md). FitMatch is still raw SQL.

## Context
Vapor's Fluent ORM is the idiomatic way to interact with Postgres, but FitMatch is a range-matching query (finding Equipment whose FitSpec min/max ranges contain a Member's measurements) that's awkward to express cleanly through an ORM query builder.

## Decision
Use Fluent for standard CRUD (Team, Member, Kit, Equipment, LoanRecord). Drop to raw SQL specifically for the FitMatch query.

## Consequences
CRUD needs no hand-written SQL. The one place raw SQL is used is also the app's most complex query, where hand-written SQL is clearer and easier to tune than an ORM chain.
