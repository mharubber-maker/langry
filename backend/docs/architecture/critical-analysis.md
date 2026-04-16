# Critical Analysis

This document translates the uploaded notes into implementation risks and corrective actions.

## Expected failure points if the team starts directly with endpoints

1. Status sprawl
   Every module can invent its own statuses, which breaks approvals, reversals, and reporting.
   Remedy: centralize `DocumentStatus` and route all lifecycle changes through `document_workflow`.

2. Numbering race conditions
   Concurrent document creation can produce duplicate or skipped numbers.
   Remedy: isolate document numbering in a dedicated service and later back it with transaction-safe persistence.

3. Hidden coupling between operations and accounting
   If inventory, sales, or treasury post journal entries directly, the system will become impossible to audit.
   Remedy: insert a posting boundary and define posting profiles before accounting integration.

4. Warehouse transfer asymmetry
   Treating a transfer as two loose inventory movements causes orphan records and receipt mismatches.
   Remedy: treat transfer as a document aggregate with source, destination, lines, and controlled posting.

5. Missing inventory truth controls
   Inventory balances without stock counts and adjustments create silent divergence from the physical warehouse.
   Remedy: phase-1 includes transfers, counts, adjustments, and typed inventory movements.

6. Purchasing starts too late
   Starting from purchase orders skips the internal demand signal and weakens control.
   Remedy: phase-1 introduces `purchase_requests` before `purchase_orders`.

7. Sales overpromise risk
   Without sales orders and allocation checkpoints, the invoice layer will oversell stock.
   Remedy: `sales_orders` must exist before invoice posting.

8. Accounting blind spot
   Operational ERP without journals and cost centers cannot explain profitability or WIP value.
   Remedy: scaffold accounting early, even if full posting profiles arrive in phase 2.

9. Location ambiguity
   Warehouses alone are not enough for factory-grade control.
   Remedy: preserve a path for `branches`, zones, bins, and lots without forcing overengineering on day one.

10. Premature microservices
    Splitting services too early multiplies failure modes before the core rules stabilize.
    Remedy: keep a modular monolith until workflows and posting rules mature.

11. Zero-cost purchasing leakage
    Converting approved purchase requests into purchase orders without supplier pricing corrupts valuation and approval quality.
    Remedy: insert a supplier pricing and sourcing layer that resolves an explicit supplier quote or selects a valid best-fit supplier before PO creation.

## Architectural guardrails

- No business logic in routers.
- No SQLAlchemy models inside the domain layer.
- No direct accounting posting from source modules.
- No document reaches `POSTED` without validation and audit trail.
- No transfer, count, or journal entry can finalize without domain checks.
