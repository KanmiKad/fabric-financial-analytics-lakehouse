# Fabric notebook source
from pyspark.sql import functions as F

spark.sql("CREATE SCHEMA IF NOT EXISTS gold")

members = spark.table("silver.members")
branches = spark.table("silver.branches")
accounts = spark.table("silver.accounts")
loans = spark.table("silver.loans")
snapshots = spark.table("silver.account_snapshots")
transactions = spark.table("silver.transactions")

members.select(F.xxhash64("member_id").alias("member_key"), "member_id", "segment", "join_date", "birth_year") \
    .write.format("delta").mode("overwrite").saveAsTable("gold.dim_member")
branches.select(F.xxhash64("branch_id").alias("branch_key"), "branch_id", "branch_name", "region") \
    .write.format("delta").mode("overwrite").saveAsTable("gold.dim_branch")
accounts.select(F.xxhash64("account_id").alias("account_key"), "account_id", "product_type", "status", "opened_date") \
    .write.format("delta").mode("overwrite").saveAsTable("gold.dim_account")

fact_account = (snapshots.join(accounts, "account_id")
    .select(F.xxhash64("account_id").alias("account_key"), F.xxhash64("member_id").alias("member_key"),
            F.xxhash64("branch_id").alias("branch_key"), F.date_format("month_end", "yyyyMMdd").cast("int").alias("date_key"),
            "ending_balance", "product_type"))
fact_account.write.format("delta").mode("overwrite").saveAsTable("gold.fact_account_month")

transactions.select(F.xxhash64("account_id").alias("account_key"), F.date_format("posted_date", "yyyyMMdd").cast("int").alias("date_key"),
    "transaction_id", "transaction_type", F.when(F.col("direction") == "credit", F.col("amount")).otherwise(-F.col("amount")).alias("signed_amount")) \
    .write.format("delta").mode("overwrite").saveAsTable("gold.fact_transaction")

loans.select(F.xxhash64("loan_id").alias("loan_key"), F.xxhash64("member_id").alias("member_key"),
    F.xxhash64("branch_id").alias("branch_key"), "loan_id", "loan_type", "approved_amount", "outstanding_balance", "days_past_due", "interest_rate") \
    .write.format("delta").mode("overwrite").saveAsTable("gold.fact_loan_month")
