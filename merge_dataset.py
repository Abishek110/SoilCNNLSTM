import pandas as pd

def read_stm(path, column_name):
    print(f"Reading: {path}")

    df = pd.read_csv(
        path,
        skiprows=1,
        sep=r"\s+",
        header=None,
        usecols=[0, 1, 2],
        engine="python"
    )

    df.columns = ["Date", "Time", column_name]

    df["Timestamp"] = pd.to_datetime(
        df["Date"] + " " + df["Time"],
        format="%Y/%m/%d %H:%M"
    )

    return df[["Timestamp", column_name]]

# ======================
# FILE PATHS
# ======================

BASE = "SCAN/AlkaliMesa/"

sm = read_stm(
    BASE + "SCAN_SCAN_AlkaliMesa_sm_0.050800_0.050800_Stevens-Hydraprobe-Digital_1_1_20150111_20251231.stm",
    "Soil_Moisture"
)

ta = read_stm(
    BASE + "SCAN_SCAN_AlkaliMesa_ta_-2.000000_-2.000000_Campbell-HMP155_1_1_20150111_20251231.stm",
    "Air_Temperature"
)

ts = read_stm(
    BASE + "SCAN_SCAN_AlkaliMesa_ts_0.050800_0.050800_Stevens-Hydraprobe-Digital_2_1_20150111_20251231.stm",
    "Soil_Temperature"
)

p = read_stm(
    BASE + "SCAN_SCAN_AlkaliMesa_p_0.000000_0.000000_not-specified_1_1_20150111_20251231.stm",
    "Precipitation"
)

print("\nShapes before merge:")
print("SM :", sm.shape)
print("TA :", ta.shape)
print("TS :", ts.shape)
print("P  :", p.shape)

# ======================
# MERGE
# ======================

merged = sm.merge(ta, on="Timestamp", how="inner")
merged = merged.merge(ts, on="Timestamp", how="inner")
merged = merged.merge(p, on="Timestamp", how="inner")

# ======================
# OUTPUT
# ======================

print("\nMerged Shape:")
print(merged.shape)

print("\nColumns:")
print(merged.columns.tolist())

print("\nFirst 5 Rows:")
print(merged.head())

print("\nMissing Values:")
print(merged.isnull().sum())

merged.to_csv("DS1_AlkaliMesa.csv", index=False)

print("\nSUCCESS!")
print("Created: DS1_AlkaliMesa.csv")