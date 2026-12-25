-- Attrition by department
SELECT department, COUNT(*) AS employees, SUM("left") AS leavers,
       ROUND(100.0 * AVG("left"), 1) AS attrition_pct
FROM employees GROUP BY department ORDER BY attrition_pct DESC;

-- Attrition by tenure group
SELECT tenure_group, COUNT(*) AS employees, SUM("left") AS leavers,
       ROUND(100.0 * AVG("left"), 1) AS attrition_pct
FROM employees GROUP BY tenure_group ORDER BY attrition_pct DESC;

-- Attrition by income group
SELECT income_group, COUNT(*) AS employees, SUM("left") AS leavers,
       ROUND(100.0 * AVG("left"), 1) AS attrition_pct
FROM employees GROUP BY income_group ORDER BY attrition_pct DESC;

-- Attrition by job satisfaction (1 = lowest)
SELECT job_satisfaction, COUNT(*) AS employees, SUM("left") AS leavers,
       ROUND(100.0 * AVG("left"), 1) AS attrition_pct
FROM employees GROUP BY job_satisfaction ORDER BY attrition_pct DESC;

