import duckdb
import pandas as pd
import matplotlib.pyplot as plt

# Connect to DuckDB database
conn = duckdb.connect('hr_analysis.duckdb')

# -----------------------------
# 1️⃣ Overall Attrition Rate
# -----------------------------
attrition_rate = conn.execute("""
SELECT ROUND((SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)*100.0)/COUNT(*),2) AS attrition_rate
FROM employees;
""").fetchall()
print(f"Overall Attrition Rate: {attrition_rate[0][0]}%")

# -----------------------------
# 2️⃣ Attrition by Department
# -----------------------------
attrition_dept = conn.execute("""
SELECT d.department_name,
       COUNT(*) AS total_employees,
       SUM(CASE WHEN e.attrition='Yes' THEN 1 END) AS attrition_count,
       ROUND((SUM(CASE WHEN e.attrition='Yes' THEN 1 END)*100.0)/COUNT(*),2) AS attrition_percentage
FROM employees e
JOIN departments d ON e.department_id = d.department_id
GROUP BY d.department_name
ORDER BY attrition_percentage DESC;
""").fetchdf()
print("\nAttrition by Department:")
print(attrition_dept)
attrition_dept.to_csv("attrition_by_department.csv", index=False)

# -----------------------------
# 3️⃣ Average Salary by Department
# -----------------------------
avg_salary_dept = conn.execute("""
SELECT d.department_name,
       ROUND(AVG(s.salary), 2) AS avg_salary
FROM employees e
JOIN departments d ON e.department_id = d.department_id
JOIN salaries s ON e.employee_id = s.employee_id
GROUP BY d.department_name
ORDER BY avg_salary DESC;
""").fetchdf()
print("\nAverage Salary by Department:")
print(avg_salary_dept)
avg_salary_dept.to_csv("avg_salary_by_department.csv", index=False)

# -----------------------------
# 4️⃣ Top Performers
# -----------------------------
top_performers = conn.execute("""
SELECT e.first_name, e.last_name, p.rating, p.project_count
FROM employees e
JOIN performance p ON e.employee_id = p.employee_id
WHERE p.rating >= 4
ORDER BY p.rating DESC, p.project_count DESC;
""").fetchdf()
print("\nTop Performers (Rating >= 4):")
print(top_performers.head(10))
top_performers.to_csv("top_performers.csv", index=False)

# -----------------------------
# 5️⃣ Absenteeism by Department
# -----------------------------
absenteeism_dept = conn.execute("""
SELECT d.department_name,
       ROUND(AVG(a.absent_days), 2) AS avg_absent_days
FROM attendance a
JOIN employees e ON a.employee_id = e.employee_id
JOIN departments d ON d.department_id = e.department_id
GROUP BY d.department_name
ORDER BY avg_absent_days DESC;
""").fetchdf()
print("\nAverage Absenteeism by Department:")
print(absenteeism_dept)
absenteeism_dept.to_csv("absenteeism_by_department.csv", index=False)

# -----------------------------
# 6️⃣ Advanced Query 1: Salary vs Performance Correlation
# -----------------------------
salary_perf = conn.execute("""
SELECT p.rating,
       ROUND(AVG(s.salary),2) AS avg_salary
FROM performance p
JOIN salaries s ON p.employee_id = s.employee_id
GROUP BY p.rating
ORDER BY p.rating DESC;
""").fetchdf()
print("\nSalary vs Performance Rating:")
print(salary_perf)
salary_perf.to_csv("salary_vs_performance.csv", index=False)

# -----------------------------
# 7️⃣ Advanced Query 2: Attrition by Age Group
# -----------------------------
attrition_age = conn.execute("""
SELECT 
    CASE 
        WHEN age < 25 THEN '<25'
        WHEN age BETWEEN 25 AND 34 THEN '25-34'
        WHEN age BETWEEN 35 AND 44 THEN '35-44'
        WHEN age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+' 
    END AS age_group,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END) AS attrition_count,
    ROUND((SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)*100.0)/COUNT(*),2) AS attrition_percentage
FROM employees
GROUP BY age_group
ORDER BY age_group;
""").fetchdf()
print("\nAttrition by Age Group:")
print(attrition_age)
attrition_age.to_csv("attrition_by_age_group.csv", index=False)

# -----------------------------
# 8️⃣ Advanced Query 3: Absenteeism vs Attrition
# -----------------------------
absent_attrition = conn.execute("""
SELECT 
    CASE 
        WHEN a.absent_days < 5 THEN 'Low Absenteeism'
        WHEN a.absent_days BETWEEN 5 AND 14 THEN 'Medium Absenteeism'
        ELSE 'High Absenteeism' 
    END AS absenteeism_level,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN e.attrition='Yes' THEN 1 ELSE 0 END) AS attrition_count,
    ROUND((SUM(CASE WHEN e.attrition='Yes' THEN 1 ELSE 0 END)*100.0)/COUNT(*),2) AS attrition_percentage
FROM attendance a
JOIN employees e ON a.employee_id = e.employee_id
GROUP BY absenteeism_level
ORDER BY absenteeism_level;
""").fetchdf()
print("\nAbsenteeism vs Attrition:")
print(absent_attrition)
absent_attrition.to_csv("absenteeism_vs_attrition.csv", index=False)

# -----------------------------
# Optional: Plots
# -----------------------------
plt.figure(figsize=(8,5))
plt.bar(attrition_dept['department_name'], attrition_dept['attrition_percentage'], color='skyblue')
plt.title('Attrition Percentage by Department')
plt.ylabel('Attrition %')
plt.xlabel('Department')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("attrition_by_department.png")
plt.show()

plt.figure(figsize=(8,5))
plt.bar(avg_salary_dept['department_name'], avg_salary_dept['avg_salary'], color='green')
plt.title('Average Salary by Department')
plt.ylabel('Average Salary')
plt.xlabel('Department')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("avg_salary_by_department.png")
plt.show()

plt.figure(figsize=(8,5))
plt.bar(salary_perf['rating'].astype(str), salary_perf['avg_salary'], color='orange')
plt.title('Average Salary by Performance Rating')
plt.ylabel('Average Salary')
plt.xlabel('Performance Rating')
plt.tight_layout()
plt.savefig("salary_vs_performance.png")
plt.show()

# Close connection
conn.close()
