"""Recreates the synthetic dataset. The CSV file is already included,
so you only need this if you want to change the data."""
import csv
import random
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def save(path, header, rows):
    with open(ROOT / path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def employees():
    random.seed(42)
    rows = []
    for i in range(1, 1001):
        tenure = random.randint(0, 15)
        income = random.randrange(25000, 140001, 1000)
        satisfaction = random.randint(1, 4)
        chance = 0.08 + (0.18 if tenure < 2 else 0) + (0.14 if satisfaction == 1 else 0) \
            + (0.08 if income < 45000 else 0)
        rows.append([f"E{i:04d}", random.choice(["IT", "Sales", "Finance", "HR", "Operations"]),
                     tenure, income, satisfaction, "Yes" if random.random() < chance else "No"])
    save("employees.csv",
         ["employee_id", "department", "tenure_years", "monthly_income",
          "job_satisfaction", "attrition"], rows)


if __name__ == "__main__":
    employees()
    print("Dataset created.")
