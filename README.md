# Financial Analytics Lakehouse on Microsoft Fabric

Self-directed proof of concept demonstrating a Microsoft Fabric medallion architecture for synthetic retail-financial data. This repository is portfolio work, not a production implementation and not derived from an employer system.

## Business goal

Unify member, deposit, lending, and transaction data into governed Delta tables that support portfolio growth, relationship depth, delinquency exposure, and branch performance reporting.

## Architecture

```mermaid
flowchart TD
    A["Synthetic CSV sources"] --> B["Fabric pipeline"]
    B --> C["Bronze Delta tables"]
    C --> D["Silver validation and conformance"]
    D --> E["Gold star schema"]
    E --> F["Power BI semantic model"]
    D --> G["Quality and audit tables"]
```

## Repository contents

- `data/landing/`: reproducible synthetic source files
- `notebooks/`: Fabric-ready PySpark notebooks for Bronze, Silver, Gold, and quality processing
- `pipelines/`: illustrative Fabric Data Factory pipeline definition
- `semantic-model/`: Power BI star-schema, measures, and report specification
- `docs/`: deployment, architecture, operations, and validation guidance
- `tests/`: local source-data tests

## Demonstrated capabilities

- OneLake/Lakehouse organization and Delta tables
- Parameterized, incremental ingestion with batch IDs and watermarks
- Schema enforcement, quarantine, deduplication, and referential checks
- Slowly changing member attributes and monthly account snapshots
- Gold dimensional model and business-ready measures
- Pipeline auditing, reconciliation, and replay guidance
- Direct Lake-oriented Power BI semantic-model design

## Quick local validation

```powershell
python -m pip install -r requirements.txt
python src/generate_synthetic_data.py
python -m pytest tests -q
```

## Fabric implementation

Follow [`docs/fabric-deployment.md`](docs/fabric-deployment.md). The JSON and notebooks are source-controlled design assets; workspace item IDs and connections must be configured after import. Screenshots and run evidence should only be added after execution in a real Fabric workspace.

## Responsible presentation

Describe this project as a **self-directed Microsoft Fabric proof of concept using synthetic data**. Do not present the included run expectations as evidence that Fabric execution has already occurred.
