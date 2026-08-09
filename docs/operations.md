# Operations and recovery

- A failed run retains its `batch_id` and audit error text.
- Bronze is append-only; replay starts from the failed Silver or Gold activity.
- MERGE operations use stable business keys to make replay idempotent.
- Watermarks advance only after the dependent activity succeeds.
- Invalid records enter a quarantine Delta table with rule and batch metadata.
- A monthly reconciliation compares landing, Bronze, Silver, and Gold counts.
- Critical failures include duplicate business keys, orphaned facts, negative approved limits, and missing month-end dates.
