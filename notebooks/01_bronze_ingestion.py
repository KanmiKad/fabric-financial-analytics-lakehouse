# Fabric notebook source
from pyspark.sql import functions as F
from pyspark.sql.types import StringType

SOURCES = ["members", "branches", "accounts", "loans", "transactions", "account_snapshots"]

spark.sql("CREATE SCHEMA IF NOT EXISTS bronze")
spark.sql("CREATE SCHEMA IF NOT EXISTS audit")

for source in SOURCES:
    path = f"{LANDING_ROOT}/{source}.csv"
    incoming = (spark.read.option("header", True).option("mode", "PERMISSIVE").csv(path)
        .withColumn("_source_file", F.input_file_name())
        .withColumn("_batch_id", F.lit(BATCH_ID))
        .withColumn("_ingested_at", F.current_timestamp()))
    incoming.write.format("delta").mode("append").option("mergeSchema", "false").saveAsTable(f"bronze.{source}")

    spark.createDataFrame([(BATCH_ID, source, incoming.count(), "BRONZE_SUCCEEDED")],
        "batch_id string, entity string, row_count long, status string") \
        .withColumn("recorded_at", F.current_timestamp()) \
        .write.format("delta").mode("append").saveAsTable("audit.load_event")
