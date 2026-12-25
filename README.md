# Employee Attrition Analysis

**Goal:** See which groups leave more often.

**Data:** `employees.csv`, 1,000 employees. The data is synthetic, and its patterns were built into the generator, so the findings are for practice only.


## Dashboard

![Dashboard](dashboard.png)

Built with Python (Matplotlib) by `dashboard.py`.

## Run it on your PC
You need [Python 3.10 or newer](https://www.python.org/downloads/) (on Windows, tick **Add python.exe to PATH**). SQL runs in SQLite, which comes with Python.

Click **Code > Download ZIP** (or Fork, then `git clone`), unzip, open a terminal in that folder and run:

**Windows**
```
py -m pip install -r requirements.txt
py analysis.py
```

**Mac / Linux**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python analysis.py
```

The run validates the data, prints the SQL results and saves an Excel report.
Rebuild the dashboard with `py dashboard.py` and run the tests with `py -m unittest discover -s tests` (Mac / Linux: use `python`).

## How it works
CSV -> data quality checks -> star schema in SQLite -> SQL analysis -> statistics -> Excel report

| Technique | Where |
|---|---|
| Star schema and view | `sql/schema.sql` |
| CTE, RANK, NTILE quartiles, pivot, HAVING | `sql/queries.sql` |
| Validation, permutation test, Excel export with chart | `analysis.py` |
| Unit tests | `tests/test_analysis.py` |
| Dashboard image | `dashboard.py`, `style.py` |

`generate_data.py` recreates the synthetic data (optional).

## Findings
- Overall attrition is 15.4% (154 leavers).
- New joiners (0-1 years): 30.0% against 13.2% for others (significant, p < 0.001).
- Lowest job satisfaction: 26.3% against 11.7% (significant, p < 0.001).
- Income below 45,000: 20.5% against 14.4%. This is **not** significant at 5% (p = 0.057).
- Department differences are small and were not significance-tested.

## Power BI dashboard (to be built)
Load the CSV with **Get data > Text/CSV**, then add:
- `Employees = COUNTROWS(employees)`
- `Leavers = CALCULATE([Employees], employees[attrition] = "Yes")`
- `Attrition % = DIVIDE([Leavers], [Employees])`
- Cards, attrition by department, tenure and satisfaction, department slicer.
