import pandas as pd 

df=pd.read_csv("company_data.csv")

# Bonus (Finance Analyst Style)
# Find top 5 highest-paid employees.
# Find bottom 5 lowest-paid employees.
# Calculate total payroll expense.
# Calculate average salary of each performance category.
# Find the department contributing the most to payroll.

print(df.sort_values(by="Salary",ascending=False).head())
print(df.sort_values(by="Salary").head())





