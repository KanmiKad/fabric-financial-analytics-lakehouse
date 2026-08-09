# Fabric notebook source
from pyspark.sql import functions as F

checks = []
def record(name, failures, severity="ERROR"):
    checks.append((BATCH_ID, name, int(failures), severity, "PASS" if failures == 0 else "FAIL"))

record("duplicate_members", spark.table("silver.members").groupBy("member_id").count().filter("count > 1").count())
record("orphan_accounts", spark.table("silver.accounts").join(spark.table("silver.members"), "member_id", "left_anti").count())
record("orphan_transactions", spark.table("silver.transactions").join(spark.table("silver.accounts"), "account_id", "left_anti").count())
record("negative_approved_loans", spark.table("silver.loans").filter("approved_amount < 0").count())
record("missing_snapshot_month", spark.table("silver.account_snapshots").filter("month_end IS NULL").count())

spark.createDataFrame(checks, "batch_id string, check_name string, failure_count long, severity string, status string") \
    .withColumn("checked_at", F.current_timestamp()).write.format("delta").mode("append").saveAsTable("audit.quality_result")

critical = sum(row[2] for row in checks if row[3] == "ERROR")
assert critical == 0, f"Critical data-quality failures: {critical}"
