# Execution Roadmap

## Phase 0: foundation

- Initialize project structure
- Freeze shared enums and response contracts
- Add CI, Docker, Alembic, and unit-test baseline

## Phase 1: operational control

- `document_number_series`
- `document_status_history`
- `branches`
- `inventory_txn_types`
- `stock_transfers`
- `stock_counts`
- `inventory_adjustments`
- `purchase_requests`
- `sales_orders`

## Phase 2: operational completion

- `purchase_orders`
- `purchase_receipts`
- `supplier_product_prices`
- `request_for_quotations`
- `supplier_quotations`
- `quotation_negotiation_rounds`
- `supplier_quotation_awards`
- `sales_invoices`
- `production_orders`
- `material_issues`
- `production_receipts`
- `qc`

## Phase 3: financial truth

- `account_types`
- `accounts`
- `journal_entries`
- `journal_entry_lines`
- `cost_centers`
- `cost_elements`
- `document_accounting_profiles`

## Current state

- phases 0 and 1 are scaffolded
- master data backbone is scaffolded
- purchase orders, purchase receipts, sales invoices, and posting profiles are scaffolded
- supplier pricing and sourcing are scaffolded
- RFQ and supplier quotation flow are scaffolded
- comparison matrix, negotiation rounds, and award control are scaffolded
- production orders, material issues, production receipts, QC, and costing core are scaffolded
- BOMs, production routings, repositories, and in-memory integration tests are scaffolded

## Phase 4: optimization

- read models
- dashboards
- alerts
- worker jobs
- exports
