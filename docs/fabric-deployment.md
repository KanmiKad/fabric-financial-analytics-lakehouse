# Fabric deployment guide

## Prerequisites

- Microsoft Fabric capacity or trial
- Workspace contributor access
- Lakehouse named `FinancialAnalyticsLakehouse`
- Data pipeline and notebook permissions

## Deployment

1. Create a Fabric workspace and Lakehouse.
2. Upload `data/landing` beneath `Files/landing` in the Lakehouse.
3. Import the four notebooks and attach each to the Lakehouse.
4. Replace `YOUR_LAKEHOUSE_ABFS_ROOT` in notebook configuration with the OneLake ABFS root.
5. Re-create or import the pipeline design from `pipelines/pl_financial_lakehouse.json` and bind its notebook activities.
6. Run Bronze, Silver, Gold, then Quality in sequence.
7. Confirm audit reconciliation and zero critical quality failures.
8. Create a Power BI semantic model from the Gold tables using the relationship and measure specification.
9. Capture workspace, pipeline-run, Lakehouse-table, and report screenshots as implementation evidence.

## Expected evidence

- Successful pipeline run with activity durations
- Bronze, Silver, Gold, quarantine, watermark, and audit tables
- Row-count reconciliation for one `batch_id`
- Power BI model relationships and report pages

The repository contains no Fabric workspace IDs, tenant IDs, secrets, or connection strings.
