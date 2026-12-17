# Geomagnetic Storms Data Preprocessing

This repository contains datasets, Python scripts, and Jupyter notebooks used to preprocess, analyze, and visualize geomagnetic and solar-wind measurements from 1998 through 2024.

The project combines hourly geomagnetic range-index data from three Canadian magnetic observatories with ACE solar-wind measurements and F10.7 solar radio flux data. It also calculates distributions, correlations, time-lag relationships, and extreme geomagnetic events.

## Contents

- `Raw_Magnetic_Readings/` — original NRCan `.minC2` magnetic recordings for the Fort Churchill (FCC), Ottawa (OTT), and Resolute (RES) observatories.
- `Hourly_Range_Index/` — processed hourly range-index CSV files and station, monthly, daily, yearly, and combined data products.
- `Solar_Wind_Data/` — ACE solar-wind measurements, including H+ density, H+ speed, B<sub>z</sub>, and dynamic pressure products.
- `Solar_Flux/` — daily, monthly, and yearly F10.7 solar radio flux data.
- `Extreme_Event/` — top hourly and daily geomagnetic events and plots for extreme-event periods.
- `Plots/` — distributions, heatmaps, time-series plots, correlations, and time-lag visualizations.
- `Data Inventory and Quality Control/` — dataset inventory and quality-control statistics.
- `Data Reader/` — Python scripts and notebooks for conversion, aggregation, plotting, and analysis.
- `Writeup.ipynb` — primary analysis notebook containing the methods, observations, and results.
- `Part 1.docx` — supplementary written report.

## Data Sources and Coverage

| Dataset | Coverage | Resolution |
|---|---:|---:|
| FCC, OTT, and RES hourly range index | 1998–2024 | 1 hour |
| ACE H+ density, H+ speed, and B<sub>z</sub> | 1998–2024 | Approximately 64 seconds |
| F10.7 solar radio flux | 1947–2025 | 1 day |

The magnetic stations use the following identifiers:

- **FCC** — Fort Churchill
- **OTT** — Ottawa
- **RES** — Resolute

## Analysis Topics

The notebooks and output files cover:

- Missing-value and data-resolution checks
- Hourly, daily, monthly, and yearly aggregation
- Descriptive statistics and percentile distributions
- Magnetic-range histograms and heatmaps
- Seasonal and hour-of-day activity patterns
- ACE solar-wind component trends
- Dynamic pressure calculation
- Station-to-station and solar-wind correlations
- Correlations between geomagnetic activity and solar-wind variables at multiple time lags
- Identification and plotting of extreme geomagnetic events
- F10.7 solar flux cleaning and comparison with geomagnetic activity

## Setup

Run the notebooks and scripts from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install jupyter pandas numpy matplotlib seaborn scipy statsmodels scikit-learn feature_engine
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Usage

Open the primary analysis notebook:

```bash
jupyter notebook Writeup.ipynb
```

Additional notebooks are located in `Data Reader/`, including:

- `data_inventory.ipynb` — data inventory, quality control, aggregation, correlations, and extreme-event analysis
- `Moving Average.ipynb` — time-series moving-average and time-lag work

For a script-based workflow:

```bash
python "Data Reader/solar_wind_reader.py"
python "Data Reader/HRI_reader.py"
python "Data Reader/moving_averages.py"
python "Data Reader/solar_wind_plotter.py"
```

Some of the scripts contain local file paths or plotting code that is commented out. Review paths and active cells before running them outside the original environment.

## Raw Magnetic Data Conversion

The raw `.minC2` files can be converted to CSV on Unix-like environments with:

```bash
cd Raw_Magnetic_Readings
bash convert_to_csv.sh
```

The conversion script uses `sed` to split each record into comma-separated fields. Station-specific copies are also available under `Raw_Magnetic_Readings/FCC/`, `OTT/`, and `RES/`.

## Key Output Files

- `Hourly_Range_Index/Daily_HR_COMBINED.csv` — combined daily station data
- `Hourly_Range_Index/Yearly_HR_COMBINED.csv` — combined yearly station data
- `Hourly_Range_Index/Hourly_HR_FCC.csv`, `Hourly_HR_OTT.csv`, `Hourly_HR_RES.csv` — combined hourly station data
- `Solar_Wind_Data/SolarWind_FORMAT1_COMBINED.csv` — combined solar-wind data
- `Solar_Wind_Data/P_dyn+SolarWind_FORMAT1_COMBINED.csv` — solar-wind data with dynamic pressure
- `Solar_Wind_Data/Bz_SOUTH_Quantitative_Values.csv` — southward B<sub>z</sub> statistics
- `Solar_Flux/Yearly_Solar_Flux.csv` — resampled yearly F10.7 data
- `Data Inventory and Quality Control/Overall_Dataset_Inventory.csv` — source coverage and quality summary
- `Extreme_Event/Top_10_*_Events.csv` — sustained extreme-event intervals
- `Extreme_Event/Top_20_*_Hours.csv` — highest individual hourly values
- `Extreme_Event/Top_20_*_Days.csv` — highest daily values

## Notes

- CSV files may contain missing values and invalid placeholders, including `NaN` and `99999`.
- Raw and processed data should be cleaned and aligned by timestamp before model training or final statistical comparisons.
- Solar-wind timestamps are approximately minute-resolution, while geomagnetic, hourly distribution, and solar-flux products use coarser resolutions.
- `Data Inventory and Quality Control/Overall_Dataset_Inventory.csv` provides a useful high-level summary of record counts and missing-data percentages.
