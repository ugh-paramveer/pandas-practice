import pandas as pd 

df=pd.read_csv("company_data.csv")


#level-6 Aggregation
# Find average salary.
# Find maximum salary.
# Find minimum salary.
# Find total salary paid.
# Find average experience. 
#------------------------------
print(df["Salary"].mean().round(2))
print(df["Salary"].max())
print(df["Salary"].min())
print(df["Salary"].sum())
print(df["Experience"].mean())