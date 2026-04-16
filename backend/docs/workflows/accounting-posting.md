# Accounting Posting Workflow

1. Validate source document eligibility.
2. Resolve posting profile by document type and event.
3. Build draft journal entry lines.
4. Verify balance and cost-center requirements.
5. Persist journal entry and source audit reference.
6. Mark source document as posted.

## Guardrails

- posting must be idempotent
- source and journal references must be traceable
- reversal must use a dedicated reversal flow, never silent edits
