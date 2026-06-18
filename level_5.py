import pandas as pd 

df=pd.read_csv("company_data.csv")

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
df["Bonus"]=[
    10000 if salary >=80000
    else 5000 if salary >=60000
    else 2000   
    for salary in df["Salary"] 
            ]
df["Seniority"]=[
    'Senior' if experience >=6
    else "Mid" if experience >=3
    else "Junior"   
    for experience in df["Experience"] 
            ]