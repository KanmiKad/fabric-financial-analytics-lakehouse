from pathlib import Path
import csv, random
from datetime import date, timedelta

random.seed(20260808)
OUT = Path(__file__).parents[1] / "data" / "landing"
OUT.mkdir(parents=True, exist_ok=True)

def write(name, fields, rows):
    with (OUT / f"{name}.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

branches = [{"branch_id":f"B{i:02}","branch_name":f"Community Branch {i}","region":["North","Central","South"][i%3]} for i in range(1,7)]
members=[]
for i in range(1,501):
    members.append({"member_id":f"M{i:06}","segment":random.choice(["Core","Growth","Emerging","Established"]),"join_date":date(2012,1,1)+timedelta(days=random.randrange(4800)),"birth_year":random.randint(1945,2003)})
accounts=[]
for i in range(1,751):
    accounts.append({"account_id":f"A{i:07}","member_id":random.choice(members)["member_id"],"branch_id":random.choice(branches)["branch_id"],"product_type":random.choice(["Chequing","Savings","Term Deposit"]),"status":"Active","opened_date":date(2018,1,1)+timedelta(days=random.randrange(2800)),"credit_limit":random.choice([0,0,500,1000,2500])})
loans=[]
for i in range(1,251):
    approved=random.randrange(5,81)*5000
    loans.append({"loan_id":f"L{i:06}","member_id":random.choice(members)["member_id"],"branch_id":random.choice(branches)["branch_id"],"loan_type":random.choice(["Mortgage","Personal Loan","Line of Credit"]),"opened_date":date(2018,1,1)+timedelta(days=random.randrange(2800)),"approved_amount":approved,"outstanding_balance":round(approved*random.uniform(.08,.98),2),"days_past_due":random.choices([0,15,30,60,90],[86,5,4,3,2])[0],"interest_rate":round(random.uniform(.029,.109),6)})
transactions=[]
for i in range(1,6001):
    transactions.append({"transaction_id":f"T{i:09}","account_id":random.choice(accounts)["account_id"],"posted_date":date(2025,1,1)+timedelta(days=random.randrange(577)),"transaction_type":random.choice(["Purchase","Payroll","Transfer","Bill Payment"]),"direction":random.choice(["debit","credit"]),"amount":round(random.uniform(5,2500),2)})
snapshots=[]
for a in accounts:
    base=random.uniform(100,25000)
    for month in range(12):
        y=2025+(11+month)//12; m=(11+month)%12+1
        nxt=date(y+(m==12),1 if m==12 else m+1,1); month_end=nxt-timedelta(days=1)
        snapshots.append({"account_id":a["account_id"],"month_end":month_end,"ending_balance":round(max(0,base+random.gauss(month*45,700)),2)})

write("branches", branches[0].keys(), branches); write("members", members[0].keys(), members)
write("accounts", accounts[0].keys(), accounts); write("loans", loans[0].keys(), loans)
write("transactions", transactions[0].keys(), transactions); write("account_snapshots", snapshots[0].keys(), snapshots)
print({p.name: sum(1 for _ in p.open())-1 for p in OUT.glob("*.csv")})
