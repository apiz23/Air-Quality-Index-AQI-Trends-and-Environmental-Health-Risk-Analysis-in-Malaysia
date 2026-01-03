import pandas as pd

print("===== STARTING AQI ETL PROCESS =====")

# =================================================
# EXTRACT
# =================================================
annual_api_df = pd.read_csv("data/annual_api_1998_2020.csv")
air_pollution_df = pd.read_csv("data/air_pollution_daily.csv")
apims_df = pd.read_csv("data/apims_station_aqi.csv")

print("All AQI datasets loaded successfully.")

# =================================================
# TRANSFORM 1
# Annual Max & Min API (1998–2020)
# =================================================
print("\n--- Processing Annual API Dataset ---")

annual_api_df.columns = (
    annual_api_df.columns
    .str.lower()
    .str.strip()
    .str.replace(" ", "_")
)

annual_api_df["year"] = pd.to_numeric(
    annual_api_df["year"], errors="coerce"
)

annual_api_df["maximum"] = pd.to_numeric(
    annual_api_df["maximum"], errors="coerce"
)

annual_api_df["minimum"] = pd.to_numeric(
    annual_api_df["minimum"], errors="coerce"
)

annual_api_df = annual_api_df.dropna(subset=["year"])

print("Annual API data cleaned.")

# =================================================
# TRANSFORM 2
# Monthly / Daily Air Pollution Data
# =================================================
print("\n--- Processing Air Pollution Dataset ---")

air_pollution_df.columns = (
    air_pollution_df.columns
    .str.lower()
    .str.strip()
)

air_pollution_df["date"] = pd.to_datetime(
    air_pollution_df["date"], errors="coerce"
)

air_pollution_df = air_pollution_df.dropna(subset=["date"])

air_pollution_df["concentration"] = pd.to_numeric(
    air_pollution_df["concentration"], errors="coerce"
)

air_pollution_df = air_pollution_df.dropna(subset=["concentration"])

air_pollution_df["year"] = air_pollution_df["date"].dt.year

# Aggregate yearly pollutant concentration
air_pollution_yearly = (
    air_pollution_df
    .groupby(["year", "pollutant"], as_index=False)
    .agg({"concentration": "mean"})
)

print("Air pollution data cleaned & aggregated.")

# =================================================
# TRANSFORM 3
# APIMS Station-Based AQI Data
# =================================================
print("\n--- Processing APIMS Station Dataset ---")

apims_df.columns = (
    apims_df.columns
    .str.lower()
    .str.strip()
)

# Convert Time column
apims_df["time"] = pd.to_datetime(
    apims_df["time"], errors="coerce"
)

apims_df = apims_df.dropna(subset=["time"])

# Convert wide → long format
apims_long = apims_df.melt(
    id_vars=["time"],
    var_name="station",
    value_name="aqi"
)

apims_long["aqi"] = pd.to_numeric(
    apims_long["aqi"], errors="coerce"
)

apims_long = apims_long.dropna(subset=["aqi"])

# Extract year
apims_long["year"] = apims_long["time"].dt.year

# Aggregate yearly AQI per station
apims_yearly = (
    apims_long
    .groupby(["year", "station"], as_index=False)
    .agg({"aqi": "mean"})
)

print("APIMS station data cleaned & transformed.")

# =================================================
# LOAD
# =================================================
annual_api_df.to_csv(
    "data/annual_api_clean.csv",
    index=False
)

air_pollution_yearly.to_csv(
    "data/air_pollution_yearly_clean.csv",
    index=False
)

apims_yearly.to_csv(
    "data/apims_station_yearly_clean.csv",
    index=False
)

print("\n===== AQI ETL COMPLETED SUCCESSFULLY =====")
print("Output files created:")
print("- annual_api_clean.csv")
print("- air_pollution_yearly_clean.csv")
print("- apims_station_yearly_clean.csv")
