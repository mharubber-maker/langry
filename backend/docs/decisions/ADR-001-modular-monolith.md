# ADR-001: Modular Monolith First

## Status

Accepted

## Context

The uploaded project definition covers inventory, purchasing, sales, production, treasury, and accounting. That is already a large domain surface. Starting with microservices would create orchestration and consistency problems before the core business rules are stable.

## Decision

Use a modular monolith with explicit domain boundaries and workflow services.

## Consequences

- simpler debugging
- fewer distributed consistency failures
- easier migration path later for selected modules
- faster delivery of critical operational controls
