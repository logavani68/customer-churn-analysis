from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root / "data" / "customer_churn_raw.csv")
print("Raw rows:", len(df))

df = df.drop_duplicates()
df["gender"] = df["gender"].str.strip().str.title()

# Fill blank totals with monthly charges x months (an estimate; 0 for new customers)
df["total_charges"] = df["total_charges"].fillna(
    (df["monthly_charges"] * df["tenure_months"]).round(2))

df["tenure_group"] = pd.cut(df["tenure_months"], [-1, 11, 36, 72],
                            labels=["0-11 months", "12-36 months", "37-72 months"])

df.to_csv(root / "output" / "customer_churn_clean.csv", index=False)
print("Clean rows:", len(df))
