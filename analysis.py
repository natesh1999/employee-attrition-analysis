import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pandas as pd
from common import bar_chart, run_sql

df = pd.read_csv(HERE / "employees.csv")
print(f"Rows: {len(df)} | Missing values: {df.isna().sum().sum()} | Duplicate IDs: {df.employee_id.duplicated().sum()}")

df["left"] = (df.attrition == "Yes").astype(int)
df["tenure_group"] = pd.cut(df.tenure_years, [-1, 1, 5, 10, 100], labels=["0-1 yrs", "2-5 yrs", "6-10 yrs", "11+ yrs"]).astype(str)
df["income_group"] = pd.cut(df.monthly_income, [0, 44999, 80000, 10**9], labels=["Below 45k", "45k-80k", "Above 80k"]).astype(str)

print("\n== KPIs ==")
print(f"Employees: {len(df):,}")
print(f"Leavers: {df.left.sum():,}")
print(f"Attrition rate: {df.left.mean():.1%}")

run_sql(df, "employees", HERE / "queries.sql")

charts = HERE / "charts"
orders = {"tenure_group": ["0-1 yrs", "2-5 yrs", "6-10 yrs", "11+ yrs"],
          "income_group": ["Below 45k", "45k-80k", "Above 80k"]}
for column, order in orders.items():
    name = column.split("_")[0]
    bar_chart(df.groupby(column).left.mean().reindex(order) * 100, f"Attrition by {name} group", "Attrition %", charts / f"attrition_by_{name}.png")
