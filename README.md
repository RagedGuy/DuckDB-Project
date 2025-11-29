
# HR Analytics Project using DuckDB & Python

## Project Overview

This project performs comprehensive HR analytics on a simulated company dataset using DuckDB and Python. The goal is to gain insights into employee attrition, performance, salary, and absenteeism, enabling data-driven HR decision-making.

The dataset includes:

* 1,000 employees
* 5 departments: HR, Finance, Engineering, Sales, Marketing
* Salary, performance ratings, project counts, and attendance records
* Attrition information (whether the employee has left the company)

---

## Tools & Technologies

* DuckDB – Fast SQL database for analysis
* Python – Data manipulation and analysis
* Pandas – Dataframes for handling query results
* Matplotlib – Visualizations for insights
* CSV files – Employees, Departments, Salaries, Performance, Attendance

---

## Key Analysis Performed

1. Overall Attrition Rate – Percentage of employees who left the company
2. Attrition by Department – Identify high-risk departments
3. Average Salary by Department – Salary trends across departments
4. Top Performers – Employees with high performance ratings
5. Absenteeism by Department – Average absent days per department
6. Salary vs Performance Correlation – Relationship between pay and performance
7. Attrition by Age Group – Age-wise employee turnover patterns
8. Absenteeism vs Attrition – How absenteeism affects attrition

---

## Project Structure


DuckDB_HR_Analytics/
│
├── hr_analysis.duckdb           # DuckDB database file
├── hr_analysis.py               # Python script with SQL queries & plots
├── employees.csv                # Employee dataset
├── departments.csv              # Department dataset
├── salaries.csv                 # Salary dataset
├── performance.csv              # Performance dataset
├── attendance.csv               # Attendance dataset
├── attrition_by_department.csv  # Output CSV
├── avg_salary_by_department.csv # Output CSV
├── top_performers.csv           # Output CSV
├── absenteeism_by_department.csv# Output CSV
├── salary_vs_performance.csv    # Output CSV
├── attrition_by_age_group.csv   # Output CSV
├── absenteeism_vs_attrition.csv # Output CSV
├── attrition_by_department.png  # Output plot
├── avg_salary_by_department.png # Output plot
├── salary_vs_performance.png    # Output plot
└── README.md                    # Project description (this file)


---

## How to Run

1. Clone or download the project.
2. Make sure all CSV files are in the same folder as `hr_analysis.py` and `hr_analysis.duckdb`.
3. Install required Python packages:

```bash
pip install duckdb pandas matplotlib
```

4. Run the analysis script:

```bash
python hr_analysis.py
```

5. Results will be printed in the terminal, saved as CSV files, and visualized as charts (`.png` files).

---

## Key Insights

* Overall attrition in the company is ~15-16%
* Certain departments may have higher attrition rates → potential focus area for HR
* Higher performance employees generally receive higher salaries
* Absenteeism has a direct correlation with attrition

> Note: Insights are based on a simulated dataset and intended for demonstration purposes.

---

## Skills Demonstrated

* Data extraction and analysis using SQL in DuckDB
* Data manipulation and visualization with Python & Pandas
* Business insight generation and HR analytics reporting
* Building a GitHub-ready data project

---
