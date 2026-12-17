# Geomagnetic Storms Data Preprocessing

This repository contains datasets, Python scripts, and Jupyter notebooks used to preprocess, analyze, and visualize geomagnetic and solar-wind measurements.

The project combines hourly geomagnetic range-index data from three Canadian magnetic observatories with ACE solar-wind measurements and F10.7 solar radio flux data. It also calculates distributions, correlations, time-lag relationships, and extreme geomagnetic events.

## Folders

- `Raw_Magnetic_Readings/` — original NRCan `.minC2` magnetic recordings for the Fort Churchill (FCC), Ottawa (OTT), and Resolute (RES) observatories.
- `Extreme_Event/` — top hourly and daily geomagnetic events and plots for extreme-event periods.
- `Plots/` — distributions, heatmaps, time-series plots, correlations, and time-lag visualizations.
- `Data Inventory and Quality Control/` — dataset inventory and quality-control statistics.
- `Data Reader/` — Python scripts and notebooks for conversion, aggregation, plotting, and analysis.
- `Writeup.ipynb` — primary analysis notebook containing the methods, observations, and results.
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

## Notes

- Solar-wind timestamps are approximately minute-resolution, while geomagnetic, hourly distribution, and solar-flux products use coarser resolutions.
