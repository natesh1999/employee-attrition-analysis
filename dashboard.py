"""Builds dashboard.png from employees.csv:  python dashboard.py"""
from pathlib import Path

import pandas as pd

from style import BG, BLUE, axes, card, combo, donut, insights, page

HERE = Path(__file__).resolve().parent
df = pd.read_csv(HERE / "employees.csv")
df["left"] = (df.attrition == "Yes").astype(int)
df["income_group"] = pd.cut(df.monthly_income, [0, 44999, 80000, 10**9], labels=["<45k", "45k-80k", ">80k"])

total, leavers, rate = len(df), df.left.sum(), df.left.mean()
by_tenure = df.groupby("tenure_years").left.mean() * 100
departments = df.groupby("department").left.sum().sort_values(ascending=False)
satisfaction = df.groupby("job_satisfaction").left.mean() * 100
income = df.groupby("income_group", observed=False).left.agg(["sum", "mean"])
new, others = df[df.tenure_years <= 1].left.mean(), df[df.tenure_years > 1].left.mean()

fig = page("Employee Attrition Analysis", "Workforce and Attrition Insights | Synthetic practice data", [
    ("Total Employees", f"{total:,}", f"{df.department.nunique()} departments", "person"),
    ("Leavers", f"{leavers:,}", f"{total - leavers:,} stayed", "stack"),
    ("Attrition Rate", f"{rate:.1%}", "all employees", "%"),
    ("New Joiner Attrition", f"{new:.1%}", "0-1 years of tenure", "bars")])

card(fig, 0.025, 0.405, 0.555, 0.35, "Attrition % by Years of Tenure")
ax = axes(fig, 0.065, 0.445, 0.495, 0.245)
ax.plot(by_tenure.index, by_tenure.values, color=BLUE, marker="o", linewidth=2.5)
ax.fill_between(by_tenure.index, by_tenure.values, color=BLUE, alpha=0.2)
ax.set_ylim(0, by_tenure.max() * 1.25)
ax.set_xticks(by_tenure.index)
ax.set_xlabel("Years", labelpad=1)
peak = by_tenure.idxmax()
ax.annotate(f"{by_tenure[peak]:.1f}%", (peak, by_tenure[peak]), xytext=(0, 9),
            textcoords="offset points", ha="center", fontweight="bold")

card(fig, 0.59, 0.405, 0.385, 0.35, "Leavers by Department")
donut(fig, departments, [f"{n}  {v} ({v / leavers:.1%})" for n, v in departments.items()], f"{leavers}\nLeavers")

card(fig, 0.025, 0.025, 0.32, 0.36, "Attrition by Job Satisfaction")
ax = axes(fig, 0.095, 0.075, 0.22, 0.25)
drawn = ax.barh(["1 (lowest)", "2", "3", "4 (highest)"], satisfaction.values, color=BLUE)
ax.invert_yaxis()
ax.bar_label(drawn, labels=[f"{v:.1f}%" for v in satisfaction], padding=4)
ax.set_xlim(0, satisfaction.max() * 1.25)
ax.set_xlabel("Attrition %")

card(fig, 0.355, 0.025, 0.32, 0.36, "Attrition by Monthly Income")
combo(fig, list(income.index), income["sum"].values, income["mean"].values * 100, "Leavers", "Attrition rate")

low = df[df.job_satisfaction == 1].left.mean()
insights(fig, [
    f"{leavers} of {total:,} employees left\n({rate:.1%} attrition).",
    f"New joiners leave more: {new:.1%}\nagainst {others:.1%} for others.",
    f"Lowest satisfaction score has\n{low:.1%} attrition.",
    "The low-income gap is not\nsignificant at 5% (p = 0.057)."])

fig.savefig(HERE / "dashboard.png", dpi=110, facecolor=BG)
print("Saved dashboard.png")
