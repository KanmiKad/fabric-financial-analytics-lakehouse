# Fabric notebook source
from pyspark.sql import functions as F, Window

spark.sql("CREATE SCHEMA IF NOT EXISTS silver")
spark.sql("CREATE SCHEMA IF NOT EXISTS quarantine")

def latest_valid(source, key_columns, casts, required):
    df = spark.table(f"bronze.{source}")
    for column, dtype in casts.items():
        df = df.withColumn(column, F.col(column).cast(dtype))
    invalid = None
    for column in required:
        rule = F.col(column).isNull()
        invalid = rule if invalid is None else invalid | rule
    rejected = df.filter(invalid).withColumn("_rejection_reason", F.lit("MISSING_OR_INVALID_REQUIRED_VALUE"))
    accepted = df.filter(~invalid)
    order = Window.partitionBy(*key_columns).orderBy(F.col("_ingested_at").desc())
    accepted = accepted.withColumn("_rank", F.row_number().over(order)).filter("_rank = 1").drop("_rank")
    rejected.write.format("delta").mode("append").saveAsTable(f"quarantine.{source}")
    accepted.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"silver.{source}")

latest_valid("members", ["member_id"], {"join_date":"date", "birth_year":"int"}, ["member_id", "join_date"])
latest_valid("branches", ["branch_id"], {}, ["branch_id", "branch_name"])
latest_valid("accounts", ["account_id"], {"opened_date":"date", "credit_limit":"decimal(18,2)"}, ["account_id", "member_id", "product_type"])
latest_valid("loans", ["loan_id"], {"opened_date":"date", "approved_amount":"decimal(18,2)", "interest_rate":"decimal(9,6)"}, ["loan_id", "member_id"])
latest_valid("transactions", ["transaction_id"], {"posted_date":"date", "amount":"decimal(18,2)"}, ["transaction_id", "account_id", "posted_date", "amount"])
latest_valid("account_snapshots", ["account_id", "month_end"], {"month_end":"date", "ending_balance":"decimal(18,2)"}, ["account_id", "month_end", "ending_balance"])
