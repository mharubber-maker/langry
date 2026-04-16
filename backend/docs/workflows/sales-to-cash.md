# Sales To Cash Workflow

1. Create `sales_order`.
2. Validate customer and stock policy.
3. Approve and reserve allocation.
4. Deliver or dispatch.
5. Post sales invoice.
6. Generate journal entry.
7. Close order after settlement.

## Failure risks addressed

- no invoice before order control
- no posting without balanced accounting entry
- no closure while goods or payment remain open
