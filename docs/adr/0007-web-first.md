# ADR 0007: Web first, iOS later

## Status
Accepted. Supersedes [ADR 0005](0005-ios-first-vs-web-first.md).

## Context
ADR 0005 put the iOS app first. The API and the web client can be built and run on Windows or Linux, while SwiftUI needs Xcode on a Mac.

## Decision
Build the web portal and the API it needs first. iOS features come later, on the same API. The [project scope](https://github.com/joncripe/steel-ledger-infra/blob/main/docs/scope.md) has the full order.

## Consequences
- The API's first client is a browser, so Google sign-in comes before Sign in with Apple ([ADR 0003](0003-sign-in-with-apple.md)).
- The API stays client-neutral, so the iOS app can use it later.
