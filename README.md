# Financial Analytics Lakehouse on Microsoft Fabric

Self-directed proof of concept demonstrating a Microsoft Fabric medallion architecture for synthetic retail-financial data. This repository is portfolio work, not a production implementation and not derived from an employer system.

## Business goal

Unify member, deposit, lending, and transaction data into governed Delta tables that support portfolio growth, relationship depth, delinquency exposure, and branch performance reporting.

## Architecture

```mermaid
flowchart TD
    A["Synthetic financial data"] --> B["Fabric pipeline"]
    B --> C["Bronze Delta tables"]
    C --> D["Silver validation and conformance"]
    D --> E["Gold star schema"]
    E --> F["Direct Lake semantic model"]
    F --> G["Power BI portfolio report"]
    D --> H["Quality and audit tables"]
```

## Repository contents

- `data/landing/`: reproducible synthetic source files
- `notebooks/`: Fabric-ready PySpark notebooks for Bronze, Silver, Gold, and quality processing
- `pipelines/`: illustrative Fabric Data Factory pipeline definition
- `semantic-model/`: Power BI star-schema, measures, and report specification
- `docs/`: deployment, architecture, operations, validation guidance, and verified screenshots
- `tests/`: local source-data tests

## Demonstrated capabilities

- OneLake/Lakehouse organization and Delta tables
- Parameterized ingestion with batch IDs and watermarks
- Schema enforcement, quarantine, deduplication, and referential checks
- Member, account, loan, transaction, branch, and monthly snapshot processing
- Gold dimensional model and business-ready measures
- Pipeline auditing, reconciliation, replay, and capacity-failure recovery
- Direct Lake semantic model with active single-direction relationships
- Power BI report backed by reusable DAX measures

## Verified Fabric implementation

The proof of concept was executed in a Microsoft Fabric trial workspace using the synthetic dataset included in this repository.

- Lakehouse: `FinancialAnalyticsLakehouse`
- Build notebook: `00_Synthetic_Medallion_Build`
- Orchestration pipeline: `Financial_Analytics_Medallion_Pipeline`
- Semantic model: `Financial_Analytics_Semantic_Model`
- Report: `Financial_Analytics_Portfolio_Report`
- Notebook execution: 20 successful Spark jobs
- Pipeline execution: successful after releasing a competing interactive Spark session
- Semantic model: six presentation tables, five active relationships, and six DAX measures

### Semantic model evidence

![Microsoft Fabric semantic model showing the presentation tables and relationships](docs/fabric-semantic-model.jpg)

### Power BI report evidence

![Power BI report showing the verified synthetic portfolio results](docs/fabric-portfolio-report.jpg)

The saved report produced these synthetic demonstration values:

| Metric | Result |
|---|---:|
| Total deposit balance | $111.56M |
| Outstanding loan balance | $29.84M |
| Delinquency rate | 12.90% |
| Transaction volume | 6K |

These values are reproducibility evidence for the synthetic proof of concept, not production financial results.

## Quick local validation

```powershell
python -m pip install -r requirements.txt
python src/generate_synthetic_data.py
python -m pytest tests -q
```

## Fabric deployment

Follow [docs/fabric-deployment.md](docs/fabric-deployment.md). Workspace item IDs and connections are environment-specific and must be configured after import. The repository assets remain safe to publish because all input data, identifiers, business rules, and results are synthetic.

## Responsible presentation

Describe this project as a **self-directed Microsoft Fabric proof of concept using synthetic data**. It demonstrates hands-on workspace execution, but it is not a production implementation and should not be represented as employer work.
