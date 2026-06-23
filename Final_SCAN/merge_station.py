import pandas as pd
import os

station = input("Enter station name: ")

BASE = f"SCAN/{station}/"

files = os.listdir(BASE)

def get_best_file(keyword):

    candidates = []

    for f in files:

        if keyword in f:

            path = os.path.join(BASE, f)

            try:
                df = pd.read_csv(
                    path,
                    skiprows=1,
                    sep=r"\s+",
                    header=None,
                    usecols=[0,1,2],
                    engine="python"
                )

                candidates.append((len(df), path))

            except:
                pass

    if not candidates:
        return None

    candidates.sort(reverse=True)

    return candidates[0][1]


def read_stm(path, column_name):

    print(f"\nUsing {column_name}:")
    print(path)

    df = pd.read_csv(
        path,
        skiprows=1,
        sep=r"\s+",
        header=None,
        usecols=[0,1,2],
        engine="python"
    )

    df.columns = ["Date","Time",column_name]

    df["Timestamp"] = pd.to_datetime(
        df["Date"] + " " + df["Time"],
        format="%Y/%m/%d %H:%M"
    )

    return df[["Timestamp",column_name]]


# Select longest SM file
sm_file = get_best_file("_sm_")

# Select longest TS file
ts_file = get_best_file("_ts_")

# TA usually only has one file
ta_file = get_best_file("_ta_")

# P usually only has one file
p_file = get_best_file("_p_")

print("\nFILES SELECTED")
print("------------------")
print("SM:", sm_file)
print("TA:", ta_file)
print("TS:", ts_file)
print("P :", p_file)

sm = read_stm(sm_file,"Soil_Moisture")
ta = read_stm(ta_file,"Air_Temperature")
ts = read_stm(ts_file,"Soil_Temperature")
p  = read_stm(p_file,"Precipitation")

merged = sm.merge(ta,on="Timestamp",how="inner")
merged = merged.merge(ts,on="Timestamp",how="inner")
merged = merged.merge(p,on="Timestamp",how="inner")

output_file = f"DS_SCAN_{station}.csv"

merged.to_csv(output_file,index=False)

print("\nSUCCESS")
print("Rows:", len(merged))
print("Columns:", merged.columns.tolist())
print("Saved:", output_file)