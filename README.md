# AQI Data Analysis Project

## Overview
This project performs Extract, Transform, Load (ETL) operations and Exploratory Data Analysis (EDA) on Air Quality Index (AQI) datasets from Malaysia. The analysis covers air pollution trends from 1998 to 2020 across multiple monitoring stations.

## Project Structure

```
project/
│
├── data/
│   ├── annual_api_1998_2020.csv           # Raw: Annual API data
│   ├── air_pollution_daily.csv            # Raw: Daily pollution measurements
│   ├── apims_station_aqi.csv              # Raw: APIMS station AQI data
│   ├── annual_api_clean.csv               # Output: Cleaned annual API
│   ├── air_pollution_yearly_clean.csv     # Output: Aggregated yearly pollution
│   └── apims_station_yearly_clean.csv     # Output: Station-based yearly AQI
│
├── etl_script.py                          # ETL pipeline
├── eda_script.py                          # Exploratory Data Analysis
└── README.md                              # This file
```

## Requirements

Install the required Python packages:

```bash
pip install pandas matplotlib geopandas shapely
```

**Dependencies:**
- `pandas` - Data manipulation and analysis
- `matplotlib` - Visualization
- `geopandas` - Geographic data handling
- `shapely` - Geometric operations

## Usage

### 1. ETL Process (`etl_script.py`)

Extracts, transforms, and loads AQI data from three raw datasets.

```bash
python etl_script.py
```

**What it does:**
- Loads three raw CSV files
- Cleans column names and converts data types
- Handles missing values
- Aggregates daily/monthly data into yearly summaries
- Transforms APIMS station data from wide to long format
- Exports three cleaned CSV files

**Output files:**
- `annual_api_clean.csv` - Cleaned annual maximum and minimum API values
- `air_pollution_yearly_clean.csv` - Yearly average pollutant concentrations
- `apims_station_yearly_clean.csv` - Yearly average AQI per monitoring station

### 2. Exploratory Data Analysis (`eda_script.py`)

Performs comprehensive analysis and visualization of the cleaned AQI data.

```bash
python eda_script.py
```

**Analyses performed:**

1. **Annual API Trend Analysis**
   - Visualizes maximum and minimum Air Pollutant Index over time
   - Identifies long-term air quality patterns

2. **Pollutant Concentration Trends**
   - Generates individual plots for each pollutant type
   - Shows yearly concentration changes

3. **Station-Based Analysis**
   - Identifies top 10 stations with highest average AQI
   - Creates horizontal bar chart ranking stations

4. **Temporal Station Trends**
   - Plots AQI trends for top 3 most polluted stations
   - Reveals station-specific air quality changes over time

5. **Correlation Analysis**
   - Calculates correlation between pollutant concentration and maximum API
   - Quantifies relationship strength

6. **Spatial Distribution Visualization**
   - Maps AQI levels across monitoring stations
   - Highlights geographical patterns in air pollution

## Data Processing Details

### ETL Transformations

**Annual API Dataset:**
- Standardizes column names (lowercase, underscores)
- Converts year, maximum, and minimum to numeric types
- Removes records with missing years

**Air Pollution Dataset:**
- Converts date column to datetime format
- Filters out invalid dates and concentrations
- Aggregates daily measurements to yearly averages by pollutant type

**APIMS Station Dataset:**
- Converts time column to datetime
- Reshapes from wide format (stations as columns) to long format
- Calculates yearly average AQI per station
- Handles missing AQI values

## Key Insights

The analysis provides insights into:
- Historical air quality trends in Malaysia (1998-2020)
- Pollutant concentration patterns over time
- Geographic distribution of air pollution
- Station-specific air quality variations
- Relationships between different pollution metrics

## Notes

- All visualizations are displayed interactively using matplotlib
- The geographic visualization uses pseudo-coordinates based on station indices
- Missing values are handled through dropna operations
- Correlation analysis merges pollution and API data by year

## License

This project is for educational and analytical purposes.

## Contact

For questions or suggestions, please contact the project maintainer.
