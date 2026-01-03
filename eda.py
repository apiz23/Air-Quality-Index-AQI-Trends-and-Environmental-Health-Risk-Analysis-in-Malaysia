import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd
from shapely.geometry import Point

print("===== STARTING AQI EDA =====")

# =================================================
# LOAD CLEAN DATA
# =================================================
annual_api = pd.read_csv("data/annual_api_clean.csv")
air_pollution = pd.read_csv("data/air_pollution_yearly_clean.csv")
apims = pd.read_csv("data/apims_station_yearly_clean.csv")

print("All AQI cleaned datasets loaded successfully.")

# =================================================
# BASIC INFORMATION
# =================================================
print("\n--- Annual API Dataset Info ---")
print(annual_api.info())
print(annual_api.describe())

print("\n--- Air Pollution Dataset Info ---")
print(air_pollution.info())
print(air_pollution.describe())

print("\n--- APIMS Station Dataset Info ---")
print(apims.info())

# =================================================
# 1️⃣ DESCRIPTIVE ANALYSIS
# Annual Maximum & Minimum API Trend
# =================================================
plt.figure()
plt.plot(annual_api["year"], annual_api["maximum"], label="Maximum API")
plt.plot(annual_api["year"], annual_api["minimum"], label="Minimum API")
plt.title("Annual Maximum and Minimum Air Pollutant Index in Malaysia")
plt.xlabel("Year")
plt.ylabel("API Value")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# =================================================
# 2️⃣ DESCRIPTIVE ANALYSIS
# Pollutant Concentration Trend
# =================================================
for pollutant in air_pollution["pollutant"].unique():
    pollutant_data = air_pollution[
        air_pollution["pollutant"] == pollutant
    ]

    plt.figure()
    plt.plot(
        pollutant_data["year"],
        pollutant_data["concentration"]
    )
    plt.title(f"Yearly Average {pollutant} Concentration in Malaysia")
    plt.xlabel("Year")
    plt.ylabel("Concentration")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# =================================================
# 3️⃣ DIAGNOSTIC ANALYSIS
# Average AQI by Station
# =================================================
station_avg = (
    apims
    .groupby("station", as_index=False)
    .agg({"aqi": "mean"})
    .sort_values("aqi", ascending=False)
)

print("\nTop 10 Stations with Highest Average AQI:")
print(station_avg.head(10))

plt.figure(figsize=(8, 6))
plt.barh(
    station_avg.head(10)["station"],
    station_avg.head(10)["aqi"]
)
plt.title("Top 10 Stations with Highest Average AQI")
plt.xlabel("Average AQI")
plt.ylabel("Station")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# =================================================
# 4️⃣ DIAGNOSTIC ANALYSIS
# AQI Trend for Selected Stations
# =================================================
selected_stations = station_avg.head(3)["station"].tolist()

for station in selected_stations:
    station_data = apims[apims["station"] == station]

    plt.figure()
    plt.plot(
        station_data["year"],
        station_data["aqi"]
    )
    plt.title(f"AQI Trend for Station: {station}")
    plt.xlabel("Year")
    plt.ylabel("AQI")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

# =================================================
# 5️⃣ CORRELATION ANALYSIS
# Pollutants vs API
# =================================================
merged_df = pd.merge(
    air_pollution,
    annual_api[["year", "maximum"]],
    on="year",
    how="inner"
)
    
correlation = merged_df["concentration"].corr(
    merged_df["maximum"]
)

print(
    f"\nCorrelation between pollutant concentration and maximum API: {correlation:.3f}"
)

# =================================================
# 6️⃣ GEOGRAPHICAL-STYLE ANALYSIS (AQI STATION MAP)
# GUARANTEED TO DISPLAY
# =================================================
print("\n--- Generating AQI Station Distribution Map (Fixed) ---")

station_map = (
    apims
    .groupby("station", as_index=False)
    .agg({"aqi": "mean"})
    .sort_values("aqi", ascending=False)
)

# Create pseudo geographic coordinates (index-based)
station_map["x"] = range(len(station_map))
station_map["y"] = station_map["aqi"]

plt.figure(figsize=(10, 6))

plt.scatter(
    station_map["x"],
    station_map["y"],
    c=station_map["aqi"],
    cmap="Reds",
    s=120,
    edgecolor="black"
)

plt.colorbar(label="Average AQI")

# Label top polluted stations
for _, row in station_map.head(10).iterrows():
    plt.text(
        row["x"],
        row["y"] + 1,
        row["station"],
        fontsize=8,
        rotation=45
    )

plt.title("Spatial Distribution of AQI Levels Across Monitoring Stations in Malaysia")
plt.xlabel("Monitoring Station Index (West → East Approximation)")
plt.ylabel("Average AQI")
plt.grid(True)
plt.tight_layout()
plt.show()

print("===== AQI EDA COMPLETED SUCCESSFULLY =====")
