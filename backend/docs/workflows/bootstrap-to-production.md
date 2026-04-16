# Bootstrap To Production

This is the end-to-end delivery pipeline from day-zero scaffold to a production-ready ERP backend.

## 1. Bootstrap

- create project structure
- define shared enums and invariants
- configure lint, type-check, tests, and Docker

## 2. Schema-first critical path

- implement Alembic baseline
- add workflow and inventory critical tables
- review indexes, checks, and naming conventions

## 3. Domain-first implementation

- write domain entities and policies
- write unit tests before repository wiring
- implement application services after domain rules stabilize

## 4. Persistence and APIs

- map repositories to SQLAlchemy
- expose minimal endpoints
- add request and response schemas

## 5. Workflow hardening

- audit every state transition
- ensure posting is idempotent
- block invalid transitions and empty documents

## 6. Integration verification

- test transfers, approvals, and posting scenarios
- test negative cases before success paths
- test fiscal locks once accounting is connected

## 7. Release readiness

- finalize environment configuration
- add backups, observability, and runbooks
- cut release only after green CI and migration review
