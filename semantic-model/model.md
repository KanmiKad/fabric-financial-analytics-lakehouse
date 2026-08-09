# Power BI semantic model

## Relationships

| From | To | Cardinality |
|---|---|---|
| `fact_account_month.member_key` | `dim_member.member_key` | Many-to-one |
| `fact_account_month.product_key` | `dim_product.product_key` | Many-to-one |
| `fact_account_month.branch_key` | `dim_branch.branch_key` | Many-to-one |
| `fact_account_month.date_key` | `dim_date.date_key` | Many-to-one |
| `fact_transaction.account_key` | `dim_account.account_key` | Many-to-one |
| `fact_loan_month.loan_key` | `dim_loan.loan_key` | Many-to-one |

Use single-direction filtering from dimensions to facts. Mark `dim_date[full_date]` as the date table.

## Core DAX measures

```DAX
Total Deposit Balance := SUM(fact_account_month[ending_balance])
Total Loan Balance := SUM(fact_loan_month[outstanding_balance])
Delinquent Loan Balance := CALCULATE([Total Loan Balance], fact_loan_month[days_past_due] > 0)
Delinquency Rate := DIVIDE([Delinquent Loan Balance], [Total Loan Balance])
Active Members := DISTINCTCOUNT(fact_account_month[member_key])
Average Relationship Balance := DIVIDE([Total Deposit Balance] + [Total Loan Balance], [Active Members])
Net Monthly Flow := SUM(fact_transaction[signed_amount])
```

## Report pages

1. Executive portfolio: deposits, loans, growth, net flow, active members
2. Lending risk: delinquency rate, exposure bands, branch and product views
3. Member relationships: products per member, tenure, relationship balance
4. Branch performance: balances, flows, member growth, and delinquency
