import streamlit as st
import xgboost as xgb
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# Load the saved model
model_filename = "xgboost_energy_model.json"
reg = xgb.XGBRegressor()
reg.load_model(model_filename)

# Define a function to create features for forecasting
def create_features(df, label=None):
    df['date'] = df.index
    df['hour'] = df['date'].dt.hour
    df['dayofweek'] = df['date'].dt.dayofweek
    df['month'] = df['date'].dt.month
    df['quarter'] = df['date'].dt.quarter
    df['year'] = df['date'].dt.year
    df['dayofyear'] = df['date'].dt.dayofyear
    df['dayofmonth'] = df['date'].dt.day
    df['weekofyear'] = df['date'].dt.isocalendar().week

    X = df[['hour', 'dayofweek', 'month', 'quarter', 'year', 'dayofyear', 'dayofmonth', 'weekofyear']]
    return X

# Streamlit app
st.title("Energy Consumption Forecasting")

# User input for forecast duration (in days)
forecast_days = st.number_input("Enter number of days to forecast:", min_value=1, max_value=30, value=7)

# Create the future dates based on the last date in the test set
last_date = pd.to_datetime('2015-01-01 00:00:00')  # Set your start date
future_dates = pd.date_range(last_date + pd.Timedelta(days=1), periods=forecast_days, freq='D')

# Generate features for future dates
future_features = pd.DataFrame(index=future_dates)
future_features['hour'] = future_features.index.hour
future_features['dayofweek'] = future_features.index.dayofweek
future_features['month'] = future_features.index.month
future_features['quarter'] = future_features.index.quarter
future_features['year'] = future_features.index.year
future_features['dayofyear'] = future_features.index.dayofyear
future_features['dayofmonth'] = future_features.index.day
future_features['weekofyear'] = future_features.index.isocalendar().week

# Make predictions
future_predictions = reg.predict(future_features)

# Create a DataFrame for the predicted values
future_predictions_df = pd.DataFrame(data=future_predictions, index=future_dates, columns=['MW_Prediction'])

# Plot the predicted future values
trace_predicted = go.Scatter(
    x=future_predictions_df.index,
    y=future_predictions_df['MW_Prediction'],
    mode='lines',
    name='Predicted Future',
    line=dict(color='red', dash='dash')
)

# Create the layout for the plot
layout = go.Layout(
    title=f"Predicted Energy Consumption for the Next {forecast_days} Days",
    xaxis=dict(title="Date"),
    yaxis=dict(title="Energy Consumption (MW)"),
    template="plotly_dark"
)

# Create the figure with only the predicted trace
fig = go.Figure(data=[trace_predicted], layout=layout)

# Show the interactive plot in Streamlit
st.plotly_chart(fig)
