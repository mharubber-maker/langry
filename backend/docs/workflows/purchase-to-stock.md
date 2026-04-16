# Purchase To Stock Workflow

1. Create `purchase_request`.
2. Approve demand.
3. Convert to purchase order.
4. Receive goods into warehouse.
5. Generate inventory transactions.
6. Trigger accounting posting profile.
7. Reconcile supplier balances.

## Failure risks addressed

- no purchase order without approved request
- no receipt without ordered quantity control
- no inventory increase without traceable source document
