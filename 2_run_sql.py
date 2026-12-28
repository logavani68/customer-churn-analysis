from pathlib import Path
import sqlite3
import pandas as pd

root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root / "output" / "customer_churn_clean.csv")

con = sqlite3.connect(root / "output" / "churn.db")
df.to_sql("customers", con, if_exists="replace", index=False)

queries = (root / "sql" / "queries.sql").read_text().split(";")
for q in filter(str.strip, queries):
    print("\n" + q.strip().splitlines()[0])
    print(pd.read_sql(q, con).to_string(index=False))
con.close()
