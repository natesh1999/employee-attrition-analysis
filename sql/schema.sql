-- Star schema: one fact table and one dimension table, plus a view with employee bands.
CREATE TABLE dim_department (department_id INTEGER PRIMARY KEY, department TEXT UNIQUE);
INSERT INTO dim_department (department) SELECT DISTINCT department FROM raw_employees ORDER BY department;

CREATE TABLE fact_employee AS
SELECT e.employee_id, d.department_id, e.tenure_years, e.monthly_income, e.job_satisfaction,
       CASE WHEN e.attrition = 'Yes' THEN 1 ELSE 0 END AS is_leaver
FROM raw_employees e
JOIN dim_department d ON d.department = e.department;

CREATE VIEW employee_view AS
SELECT f.*, d.department,
       CASE WHEN tenure_years <= 1 THEN '0-1 yrs' WHEN tenure_years <= 5 THEN '2-5 yrs'
            WHEN tenure_years <= 10 THEN '6-10 yrs' ELSE '11+ yrs' END AS tenure_group,
       CASE WHEN monthly_income < 45000 THEN 'Below 45k'
            WHEN monthly_income <= 80000 THEN '45k-80k' ELSE 'Above 80k' END AS income_group
FROM fact_employee f
JOIN dim_department d USING (department_id);
