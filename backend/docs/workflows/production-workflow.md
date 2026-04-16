# Production Workflow

1. Release production order.
2. Issue raw materials from warehouse.
3. Record operation progress.
4. Receive finished goods.
5. Capture quality decisions.
6. Post cost movements and WIP settlement.

## Critical notes

- material issue and production receipt must stay linked to the same order
- quality rejection must affect both inventory and costing logic
- standard labor can start early, but material cost should be actual
