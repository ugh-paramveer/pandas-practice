import pandas as pd 

df=pd.read_csv("company_data.csv")



#level-3 SORTING
# Sort salaries from highest to lowest.
# Sort employees by Experience.
# Sort first by Department and then Salary.
#-----------------------------------------
print(df.sort_values(by="Salary",ascending=False))
print(df.sort_values(by="Experience"))
print(df.sort_values(by=["Department", "Salary"]))
