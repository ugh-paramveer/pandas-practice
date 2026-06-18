import pandas as pd 

df=pd.read_csv("company_data.csv")

#level-1 basic operations
# Load the CSV.
# Display first 5 rows.
# Display last 5 rows.
# Find number of rows and columns.
# Display all column names.
# Display dataset information.
# Display statistical summary.
#---------------------------------
# print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.columns)
# print(df.info())
# print(df.describe())


#level-2 selection filter
# Show only Name and Salary columns.
# Show employees with Salary greater than 70,000.
# Show employees from IT department.
# Show employees from Delhi.
# Show employees with Experience greater than 5 years.
# Show IT employees earning more than 80,000.
# Show employees whose Performance is Excellent.
#-------------------------------------------
# subset=df[["Name","Salary"]]
# print(subset)
# print(df[df["Salary"]>=70000])
# print(df[df["Department"]=="IT"])
# print(df[df["City"]=="Delhi"])
# print(df[df["Experience"]>=5])
# print(df[df["Performance"]=="Excellent"])  
# print(df[(df["Salary"]>=80000) & (df["Department"]=="IT")])

#level-3 SORTING
# Sort salaries from highest to lowest.
# Sort employees by Experience.
# Sort first by Department and then Salary.
#-----------------------------------------
#print(df.sort_values(by="Salary",ascending=False))
#print(df.sort_values(by="Experience"))
#print(df.sort_values(by=["Department", "Salary"]))

#level-4 handling missing values 
# Count missing values in each column.
# Find rows containing missing values.
# Replace missing Salary with 0.
# Replace missing City with "Unknown".
# Verify no missing values remain
#----------------------------------
#(df.isnull().sum())
# df["Salary"]=df["Salary"].fillna(0)
# print(df['Salary'])
# df["City"]=df["City"].fillna("unkwonwn")
#print(df["City"])
#print(df.isnull())

#level-5 new columns
# Create a column called Bonus.
# Rule:
# Salary ≥ 80000 → 10000
# Salary ≥ 60000 → 5000
# Otherwise → 2000
# Create a column called Seniority.
# Rule:
# Experience ≥ 6 → Senior
# Experience ≥ 3 → Mid
# Otherwise → Junior
#----------------------------------
# df["Bonus"]=[
#     10000 if salary >=80000
#     else 5000 if salary >=60000
#     else 2000   
#     for salary in df["Salary"] 
#             ]
# df["Seniority"]=[
#     'Senior' if experience >=6
#     else "Mid" if experience >=3
#     else "Junior"   
#     for experience in df["Experience"] 
#             ]

#level-6 Aggregation
# Find average salary.
# Find maximum salary.
# Find minimum salary.
# Find total salary paid.
# Find average experience. 
#------------------------------
# print(df["Salary"].mean().round(2))
# print(df["Salary"].max())
# print(df["Salary"].min())
# print(df["Salary"].sum())
# print(df["Experience"].mean())

# level -7 GroupBy (Most Important)
# Average salary by department.
# Maximum salary by department.
# Employee count by department.
# Average experience by department.
# Total salary by city.
# Count employees in each city.
#-------------------------------
#print(df.groupby("Department")["Salary"].mean().round(2))
#print(df.groupby("Department")["Salary"].max())
#print(df.groupby("Department")["Salary"].count())
#print(df.groupby("Department")["Experience"].mean())
#print(df.groupby("City")["Salary"].sum())
#print(df.groupby("City")["EmployeeID"].count())

#level-8 Analyst-Level Questions
# Which department has the highest average salary?
# Which city has the highest total salary payout?
# How many Excellent performers are there?
# What is the average salary of Excellent performers?
# Which employee has the highest salary?
#-------------------------------------
print(df.groupby("Department")["Salary"].max())











