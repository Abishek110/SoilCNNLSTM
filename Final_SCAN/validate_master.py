import pandas as pd

df = pd.read_csv("Master_SCAN.csv")

print("Rows:", len(df))
print("Columns:", len(df.columns))

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows")
print(df.duplicated().sum())

print("\nStations")
print(df["Station"].value_counts())