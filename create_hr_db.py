# Creating HR Analytics Database in DuckDB
import duckdb
# Connection to DuckDB database
conn = duckdb.connect('hr_analysis.duckdb')
# Creation of tables and load data from CSV files
conn.execute("CREATE TABLE employees AS SELECT * FROM read_csv_auto('employees.csv');")
conn.execute("CREATE TABLE departments AS SELECT * FROM read_csv_auto('departments.csv');")
conn.execute("CREATE TABLE salaries AS SELECT * FROM read_csv_auto('salaries.csv');")
conn.execute("CREATE TABLE performance AS SELECT * FROM read_csv_auto('performance.csv');")
conn.execute("CREATE TABLE attendance AS SELECT * FROM read_csv_auto('attendance.csv');")
# Sample query just to verify data load
result = conn.execute("SELECT * FROM employees LIMIT 5;").fetchall()
print(result)

conn.close()
