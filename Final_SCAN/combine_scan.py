import pandas as pd
import glob

files = glob.glob("DS_SCAN_*.csv")

all_dfs = []

for file in files:

    station = file.replace("DS_SCAN_", "").replace(".csv", "")

    df = pd.read_csv(file)

    df["Station"] = station

    all_dfs.append(df)

master = pd.concat(all_dfs, ignore_index=True)

master.to_csv("Master_SCAN.csv", index=False)

print("Rows:", len(master))
print("Stations:", master["Station"].nunique())
print("Saved: Master_SCAN.csv")