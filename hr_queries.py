#Testing Code for HR Analytics - Attrition Rate Calculation 
import duckdb

conn = duckdb.connect('hr_analysis.duckdb')
# Sample
query = """
SELECT ROUND((SUM(CASE WHEN attrition='Yes' THEN 1 ELSE 0 END)*100.0)/COUNT(*),2) AS attrition_rate
FROM employees;
"""

result = conn.execute(query).fetchall()
print("Attrition Rate:", result)

conn.close()
