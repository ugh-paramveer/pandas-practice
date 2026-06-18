import pandas as pd

data={
    "name":["apple","coke","nvidia"],
    "rating":["fair","under","fair"]
}
df=pd.DataFrame(data)

df.to_csv("data.csv")