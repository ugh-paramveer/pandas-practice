import pandas as pd 

df=pd.read_csv("company_data.csv")



#level-4 handling missing values 
# Count missing values in each column.
# Find rows containing missing values.
# Replace missing Salary with 0.
# Replace missing City with "Unknown".
# Verify no missing values remain
#----------------------------------
(df.isnull().sum())
df["Salary"]=df["Salary"].fillna(0)
print(df['Salary'])
df["City"]=df["City"].fillna("unkwonwn")
print(df["City"])
print(df.isnull())