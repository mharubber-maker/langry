# Document Lifecycle Workflow

## Canonical statuses

- `DRAFT`
- `PENDING_APPROVAL`
- `APPROVED`
- `POSTED`
- `CANCELED`
- `REVERSED`
- `CLOSED`

## Flow

1. Create document in `DRAFT`.
2. Validate minimum completeness before approval.
3. Move to `PENDING_APPROVAL` when review is required.
4. Move to `APPROVED` after authorization.
5. Move to `POSTED` only when downstream side effects are ready.
6. Move to `REVERSED` only through controlled undo logic.
7. Move to `CLOSED` after final settlement or fulfillment.

## Non-negotiable controls

- Every transition is logged.
- Every posted document is immutable.
- Every reversal points back to the original business event.
