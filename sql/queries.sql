USE hr_db;

-- Query 1: Department ke hisaab se attrition
SELECT Department,
       COUNT(*) AS headcount,
       ROUND(100 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY Department
ORDER BY attrition_pct DESC;

-- Query 2: Overtime ka asar
SELECT OverTime,
       COUNT(*) AS headcount,
       ROUND(100 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY OverTime;

-- Query 3: Age group ke hisaab se attrition
SELECT AgeGroup,
       COUNT(*) AS headcount,
       ROUND(100 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY AgeGroup
ORDER BY AgeGroup;

-- Query 4: Salary band ke hisaab se attrition
SELECT IncomeBand,
       COUNT(*) AS headcount,
       ROUND(100 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY IncomeBand
ORDER BY attrition_pct DESC;

-- Query 5: Chhodne wale vs rukne wale ki average salary
SELECT Attrition,
       ROUND(AVG(MonthlyIncome)) AS avg_income
FROM employees
GROUP BY Attrition;

-- Query 6: Job satisfaction ke hisaab se attrition
SELECT JobSatisfaction,
       COUNT(*) AS headcount,
       ROUND(100 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;

-- Query 7: Top 3 risky job roles
SELECT JobRole,
       COUNT(*) AS headcount,
       ROUND(100 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY JobRole
ORDER BY attrition_pct DESC
LIMIT 3;

-- Query 8: Overtime aur salary band saath mein
SELECT OverTime, IncomeBand,
       COUNT(*) AS headcount,
       ROUND(100 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY OverTime, IncomeBand
ORDER BY attrition_pct DESC;



## Results
Dono models compare kiye. Logistic Regression ka recall aur AUC Random Forest se behtar tha, isliye use chuna.
Recall X, Precision Y, AUC Z (apne numbers daalo).
Imbalanced data ke liye class_weight="balanced" use kiya.
