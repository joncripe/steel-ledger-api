# steel-ledger-api

The API for The Steel Ledger, a portal for an armored combat team. It remembers whose gauntlets you borrowed, even if you don't.

**Stack:** Swift · Vapor · Fluent · Postgres

- [What the project is and how the repos fit together](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md)
- [Full architecture diagram](https://github.com/joncripe/steel-ledger-infra#the-plan)
- [Decisions](docs/adr/)

## The plan

```mermaid
graph LR
    Clients[Web + iOS apps] -->|REST| API[Vapor API<br/>ECS Fargate]
    API --> DB[(Postgres<br/>RDS)]
    API --> SM[Secrets Manager]
    API --> Google[Google sign-in]
```

Built so far: the design decisions and a local Postgres setup. The Vapor app is next.
