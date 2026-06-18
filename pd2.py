import pandas as pd

students = {
    "Name":["Ram","Shyam","Mohan","Ravi","Sita"],
    "Marks":[90,75,85,60,95],
    "Age":[20,21,19,22,20]
}

df = pd.DataFrame(students)
print(df["Name"])
print(f"\n{'='*45}")
print(df["Marks"])
print(f"\n{'='*45}")
print(df.head(3))
print(f"\n{'='*45}")
print(df[df["Marks"]>80])
print(f"\n{'='*45}")
print(df["Marks"].mean())
print(f"\n{'='*45}")
print(df["Marks"].max())
print(f"\n{'='*45}")
print(df.sort_values(by="Marks",ascending=False,inplace=False))
print(f"\n{'='*45}")
df["Grade"] = [
    "A" if marks >= 90
    else "B" if marks >= 80
    else "C" if marks >= 70
    else "D"
    for marks in df["Marks"]
]
print(df)
df.to_csv("students.csv",index=False)
df.to_excel("students.xlsx",index=False)




