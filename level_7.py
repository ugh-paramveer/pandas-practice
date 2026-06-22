# level -7 GroupBy (Most Important)
import pandas as pd 

df=pd.read_csv("company_data.csv")


# Average salary by department.
# Maximum salary by department.
# Employee count by department.
# Average experience by department.
# Total salary by city.
# Count employees in each city.
#-------------------------------
print(df.groupby("Department")["Salary"].mean().round(2))
print(df.groupby("Department")["Salary"].max())
print(df.groupby("Department")["Salary"].count())
print(df.groupby("Department")["Experience"].mean())
print(df.groupby("City")["Salary"].sum())
print(df.groupby("City")["EmployeeID"].count())