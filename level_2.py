import pandas as pd 

df=pd.read_csv("company_data.csv")



# level-2 selection filter
# Show only Name and Salary columns.
# Show employees with Salary greater than 70,000.
# Show employees from IT department.
# Show employees from Delhi.
# Show employees with Experience greater than 5 years.
# Show IT employees earning more than 80,000.
# Show employees whose Performance is Excellent.
# -------------------------------------------
subset=df[["Name","Salary"]]
print(subset)
print(df[df["Salary"]>=70000])
print(df[df["Department"]=="IT"])
print(df[df["City"]=="Delhi"])
print(df[df["Experience"]>=5])
print(df[df["Performance"]=="Excellent"])  
print(df[(df["Salary"]>=80000) & (df["Department"]=="IT")])