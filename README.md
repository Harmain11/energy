# energy

A Streamlit web application for forecasting energy consumption using a pre-trained XGBoost regression model.

## Overview

This project provides an interactive tool to forecast future energy consumption in megawatts (MW) based on historical time-series data. Users can specify the number of days to predict, and the app generates a plot of predicted energy consumption for that period using features derived from dates.

## Features

- Interactive input to specify forecast duration (1 to 30 days).
- Feature engineering from temporal data including hour, day of week, month, quarter, year, day of year, day of month, and week of year.
- Energy consumption prediction using a pre-trained XGBoost regression model.
- Visualization of forecast results with interactive Plotly charts.
- User-friendly web interface built with Streamlit.

## Tech Stack

- Python
- Streamlit
- XGBoost
- Pandas
- NumPy
- Plotly

## Folder Structure

- `app.py` - Main Streamlit application script that loads the model, performs feature creation, prediction, and visualization.
- `xgboost_energy_model.json` - Pre-trained XGBoost model file used for energy consumption prediction.

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/energy.git
   cd energy
   ```
2. Install dependencies:
   ```bash
   pip install streamlit xgboost pandas numpy plotly
   ```
3. Ensure that `xgboost_energy_model.json` is in the project directory.

## Usage

Run the Streamlit application using:

```bash
streamlit run app.py
```

This will open the app in your default web browser. Enter the number of days to forecast (between 1 and 30) to view the predicted energy consumption graph.

## Status

This project is under active development.