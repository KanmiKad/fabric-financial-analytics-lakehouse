# Architecture and design decisions

| Layer | Purpose | Key controls |
|---|---|---|
| Landing | Immutable source delivery | File naming, manifest, arrival timestamp |
| Bronze | Lossless Delta persistence | Source metadata, batch ID, ingestion timestamp |
| Silver | Typed and conformed records | Schema checks, deduplication, quarantine, reference integrity |
| Gold | Analytics-ready star schema | Surrogate keys, business measures, monthly grain |

The solution separates mutable current-state records from append-only transactions and monthly snapshots. Incremental processing uses `ingested_at` plus a pipeline watermark. Each run receives a `batch_id`; audit rows record read, accepted, rejected, and written counts.

Gold grain:

- `fact_transaction`: one posted transaction
- `fact_account_month`: one account per month-end
- `fact_loan_month`: one loan per month-end
- `bridge_member_account`: one member role per account

PII is deliberately absent. Synthetic stable identifiers support joins without representing real people.
