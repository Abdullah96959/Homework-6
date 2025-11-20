import pandas as pd

df = pd.read_csv("students_small.csv")

df = df.fillna(df.mean(numeric_only=True))

df["Average"] = df[["Math", "English", "Science"]].mean(axis=1)

df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 70 else "Fail")

sorted_df = df.sort_values(by="Average", ascending=False)
print(sorted_df.head(3))

sorted_df.to_csv("students_group1.csv", index=False)
