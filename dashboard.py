"""Builds dashboard.png:  python dashboard.py"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
BLUE = "#16324F"
df = pd.read_csv(HERE / "employees.csv")
fig, ax = plt.subplots(2, 2, figsize=(14, 9))
df["left"] = (df.attrition == "Yes") * 100
df["tenure"] = pd.cut(df.tenure_years, [-1, 1, 5, 10, 100], labels=["0-1 yrs", "2-5 yrs", "6-10 yrs", "11+ yrs"])
df["income"] = pd.cut(df.monthly_income, [0, 44999, 80000, 10**9], labels=["Below 45k", "45k-80k", "Above 80k"])
fig.suptitle(f"Employee Attrition Dashboard (synthetic data)\n{len(df):,} employees | {(df.attrition == 'Yes').sum()} leavers | {df.left.mean():.1f}% attrition", fontsize=15)
for a, (column, title) in zip(ax.flat, [("department", "department"), ("tenure", "tenure"), ("job_satisfaction", "job satisfaction (1 = lowest)"), ("income", "monthly income")]):
    df.groupby(column, observed=False).left.mean().plot.bar(ax=a, color=BLUE, title=f"Attrition % by {title}")
for a in ax.flat:
    a.set_xlabel("")
    a.tick_params(axis="x", rotation=0)
    a.spines[["top", "right"]].set_visible(False)
fig.tight_layout(rect=(0, 0, 1, 0.93), h_pad=3)
fig.savefig(HERE / "dashboard.png", dpi=110)
print("Saved dashboard.png")
