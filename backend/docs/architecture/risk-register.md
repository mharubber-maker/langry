# Risk Register

## Resolved in current baseline

1. Uncontrolled document lifecycles
   Mitigated by shared status enum and workflow service.

2. Missing persistence baseline
   Mitigated by phase-1 SQLAlchemy models and Alembic migration.

3. Ambiguous inventory transfer behavior
   Mitigated by dedicated aggregate and transfer tables.

4. Unbalanced journal posting risk
   Mitigated by domain validation before posting.

## Still open and must be addressed next

1. Warehouse, customer, supplier, and product master data now exist as baseline shells, but they still need full CRUD and integration tests.
   Impact: foreign keys are now defined, but operational lifecycle around these masters is still minimal.

2. Approval workflow is intentionally simplified.
   Impact: dynamic approval chains and delegated authorization are not available yet.

3. Accounting posting profiles now resolve automatically for the currently wired commercial documents, but coverage is still partial.
   Impact: purchase receipts and sales invoices can generate balanced journal entries, while the rest of the document set still needs posting integration.

4. Production and costing structures now include BOMs and routings, but operation-level tracking and live execution feedback are not implemented yet.
   Impact: production control is broader now, but detailed shop-floor execution is still simplified.

5. Integration tests exist against in-memory SQLite, but not yet against the target PostgreSQL runtime.
   Impact: repository behavior is verified structurally, but database-specific differences may still surface later.

6. Authentication and permission enforcement now exist as a development-safe stub with role expansion, but not as a full identity system.
   Impact: endpoint protection exists structurally, but real token validation and user storage are still pending.

7. Observability now includes request identifiers and timing headers, but not metrics dashboards or alerting.
   Impact: runtime tracing improved, but production-grade monitoring remains pending.

8. Competitive procurement flow is now scaffolded, but award governance is still simplified.
   Impact: RFQ issuance, supplier quotations, negotiation rounds, comparison scoring, award registration, and PO conversion now exist structurally, while committee scoring and advanced approval matrices remain pending.

9. Supplier comparison and award now exist as a baseline with static weights.
   Impact: procurement can rank and award quotations consistently, but advanced weighted criteria and committee voting are still pending.
