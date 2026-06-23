import os

BASE = "COSMOS"

print("\nStation Audit\n")

for station in sorted(os.listdir(BASE)):

    station_path = os.path.join(BASE, station)

    if not os.path.isdir(station_path):
        continue

    files = os.listdir(station_path)

    sm = len([f for f in files if "_sm_" in f])
    ts = len([f for f in files if "_ts_" in f])
    ta = len([f for f in files if "_ta_" in f])
    p  = len([f for f in files if "_p_" in f])

    print(f"{station}")
    print(f"  SM: {sm}")
    print(f"  TS: {ts}")
    print(f"  TA: {ta}")
    print(f"  P : {p}")
    print("-" * 30)