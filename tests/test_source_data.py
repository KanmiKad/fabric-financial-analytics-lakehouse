from pathlib import Path
import pandas as pd

ROOT = Path(__file__).parents[1] / "data" / "landing"

def test_business_keys_are_unique():
    keys = {"members":"member_id", "branches":"branch_id", "accounts":"account_id", "loans":"loan_id", "transactions":"transaction_id"}
    for name, key in keys.items():
        df = pd.read_csv(ROOT / f"{name}.csv")
        assert df[key].notna().all()
        assert not df[key].duplicated().any()

def test_referential_integrity():
    members = set(pd.read_csv(ROOT / "members.csv").member_id)
    accounts = pd.read_csv(ROOT / "accounts.csv")
    loans = pd.read_csv(ROOT / "loans.csv")
    transactions = pd.read_csv(ROOT / "transactions.csv")
    assert set(accounts.member_id).issubset(members)
    assert set(loans.member_id).issubset(members)
    assert set(transactions.account_id).issubset(set(accounts.account_id))

def test_balances_and_limits():
    loans = pd.read_csv(ROOT / "loans.csv")
    assert (loans.approved_amount >= 0).all()
    assert (loans.outstanding_balance >= 0).all()
    assert (loans.outstanding_balance <= loans.approved_amount).all()
