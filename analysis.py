"""Attrition pipeline: validate -> star schema -> SQL -> statistics -> Excel report.
Run:  python analysis.py
"""
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl.chart import BarChart, Reference

HERE = Path(__file__).resolve().parent


def load_and_validate(path):
    """Read the CSV and stop with a clear message if the data is bad."""
    df = pd.read_csv(path)
    checks = {
        "no missing values": not df.isna().any().any(),
        "unique employee IDs": df.employee_id.is_unique,
        "valid satisfaction score": df.job_satisfaction.between(1, 4).all(),
        "positive income": (df.monthly_income > 0).all(),
        "attrition is Yes or No": df.attrition.isin(["Yes", "No"]).all(),
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ValueError(f"Data checks failed: {', '.join(failed)}")
    print(f"Data checks passed ({len(df):,} rows)")
    return df


def build_database(df):
    con = sqlite3.connect(":memory:")
    df.to_sql("raw_employees", con, index=False)
    con.executescript((HERE / "sql" / "schema.sql").read_text(encoding="utf-8"))
    return con


def run_queries(con):
    """Return {name: DataFrame} for every '-- name:' block in queries.sql."""
    text = (HERE / "sql" / "queries.sql").read_text(encoding="utf-8")
    results = {}
    for block in text.split("-- name:")[1:]:
        name, query = block.split("\n", 1)
        results[name.strip()] = pd.read_sql_query(query, con)
    return results


def permutation_test(a, b, rounds=5000, seed=1):
    """Two-sided p-value for the difference in means between two groups."""
    rng = np.random.default_rng(seed)
    observed = abs(a.mean() - b.mean())
    pooled = np.concatenate([a, b])
    extreme = 0
    for _ in range(rounds):
        rng.shuffle(pooled)
        extreme += abs(pooled[:len(a)].mean() - pooled[len(a):].mean()) >= observed
    return (extreme + 1) / (rounds + 1)


def export_excel(results, path):
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        for name, table in results.items():
            table.to_excel(writer, sheet_name=name, index=False)
            sheet = writer.sheets[name]
            for column in sheet.columns:
                sheet.column_dimensions[column[0].column_letter].width = 18
        sheet = writer.sheets["department_scorecard"]
        rows = len(results["department_scorecard"]) + 1
        chart = BarChart()
        chart.title = "Attrition % by department"
        chart.add_data(Reference(sheet, min_col=4, min_row=1, max_row=rows), titles_from_data=True)
        chart.set_categories(Reference(sheet, min_col=1, min_row=2, max_row=rows))
        chart.x_axis.delete = chart.y_axis.delete = False
        sheet.add_chart(chart, "J2")


def main():
    df = load_and_validate(HERE / "employees.csv")
    con = build_database(df)
    results = run_queries(con)
    for name, table in results.items():
        print(f"\n== {name} ==\n{table.to_string(index=False)}")

    left = (df.attrition == "Yes").astype(float)
    print(f"\nOverall attrition: {left.mean():.1%}")
    for label, mask in [("New joiners (0-1 yrs) vs others", df.tenure_years <= 1),
                        ("Satisfaction 1 vs others", df.job_satisfaction == 1),
                        ("Income below 45k vs others", df.monthly_income < 45000)]:
        a, b = left[mask].to_numpy(), left[~mask].to_numpy()
        p = permutation_test(a, b)
        verdict = "significant" if p < 0.05 else "not significant"
        print(f"{label}: {a.mean():.1%} vs {b.mean():.1%} | p = {p:.4f} ({verdict} at 5%)")

    export_excel(results, HERE / "employees_report.xlsx")
    con.close()
    print("\nSaved employees_report.xlsx")


if __name__ == "__main__":
    main()
