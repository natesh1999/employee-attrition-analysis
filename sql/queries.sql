-- name: department_scorecard
-- Attrition by department compared with the company average
WITH company AS (SELECT AVG(is_leaver) AS company_rate FROM employee_view)
SELECT department, COUNT(*) AS employees, SUM(is_leaver) AS leavers,
       ROUND(100.0 * AVG(is_leaver), 1) AS attrition_pct,
       ROUND(100.0 * (AVG(is_leaver) - company_rate), 1) AS vs_company_points,
       RANK() OVER (ORDER BY AVG(is_leaver) DESC) AS risk_rank
FROM employee_view CROSS JOIN company
GROUP BY department ORDER BY risk_rank;

-- name: tenure_by_satisfaction
-- Attrition percentage pivot (1 = lowest satisfaction)
SELECT tenure_group,
       ROUND(100.0 * AVG(CASE WHEN job_satisfaction = 1 THEN is_leaver END), 1) AS sat_1,
       ROUND(100.0 * AVG(CASE WHEN job_satisfaction = 2 THEN is_leaver END), 1) AS sat_2,
       ROUND(100.0 * AVG(CASE WHEN job_satisfaction = 3 THEN is_leaver END), 1) AS sat_3,
       ROUND(100.0 * AVG(CASE WHEN job_satisfaction = 4 THEN is_leaver END), 1) AS sat_4
FROM employee_view GROUP BY tenure_group ORDER BY MIN(tenure_years);

-- name: income_quartiles
-- Attrition by income quartile
WITH q AS (
    SELECT monthly_income, is_leaver, NTILE(4) OVER (ORDER BY monthly_income) AS quartile
    FROM employee_view
)
SELECT quartile, MIN(monthly_income) AS min_income, MAX(monthly_income) AS max_income,
       ROUND(100.0 * AVG(is_leaver), 1) AS attrition_pct
FROM q GROUP BY quartile ORDER BY quartile;

-- name: high_risk_groups
-- Groups of 20 or more with the highest attrition
SELECT department, tenure_group, COUNT(*) AS employees,
       ROUND(100.0 * AVG(is_leaver), 1) AS attrition_pct
FROM employee_view GROUP BY department, tenure_group
HAVING COUNT(*) >= 20 ORDER BY attrition_pct DESC LIMIT 5;
