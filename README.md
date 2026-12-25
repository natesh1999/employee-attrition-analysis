# Employee Attrition Analysis

**Goal:** See which groups leave more often.

**Data:** `employees.csv`, 1,000 employees. The data is synthetic, and its patterns were built into the generator, so the findings are for practice only.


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

## Files
- `employees.csv`: synthetic data
- `queries.sql`: SQL queries
- `analysis.py`: KPIs and charts
- `common.py`: shared helpers
- `generate_data.py`: recreates the data (optional)
- `charts/`: saved charts

## Findings
- Overall attrition is 15.4% (154 leavers).
- Employees with 0-1 years leave most (30.0%).
- Income below INR 45,000 a month: 20.5% attrition.
- Lowest job satisfaction (score 1): 26.3% attrition.
- Department differences are small (13.3% to 17.4%) and should not be read as meaningful.

## Charts
![attrition_by_tenure](charts/attrition_by_tenure.png)
![attrition_by_income](charts/attrition_by_income.png)

## Power BI dashboard (to be built)
Load the CSV with **Get data > Text/CSV**, then add:
- `Employees = COUNTROWS(employees)`
- `Leavers = CALCULATE([Employees], employees[attrition] = "Yes")`
- `Attrition % = DIVIDE([Leavers], [Employees])`
- Cards, attrition by department, tenure and satisfaction, department slicer.
