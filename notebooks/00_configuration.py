# Fabric notebook source
# Configure workspace-specific paths before execution.
from datetime import datetime, timezone
from uuid import uuid4

LAKEHOUSE_ROOT = "YOUR_LAKEHOUSE_ABFS_ROOT"
LANDING_ROOT = f"{LAKEHOUSE_ROOT}/Files/landing"
BRONZE_SCHEMA = "bronze"
SILVER_SCHEMA = "silver"
GOLD_SCHEMA = "gold"
BATCH_ID = str(uuid4())
INGESTED_AT = datetime.now(timezone.utc).isoformat()
