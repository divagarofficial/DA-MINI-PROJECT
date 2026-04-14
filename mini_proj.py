# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("sales_data.csv")

# Convert 'Date' column to datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Sort data based on date
df = df.sort_values('Date')

# Set Date as index for time series analysis
df.set_index('Date', inplace=True)

# Display first few rows
print("Dataset Preview:")
print(df.head())

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Remove missing values if any
df = df.dropna()

# Calculate Moving Averages (5-day and 10-day)
df['Moving_Avg_5'] = df['Sales'].rolling(window=5).mean()
df['Moving_Avg_10'] = df['Sales'].rolling(window=10).mean()

# Create a simple trend line using index values
df['Trend'] = np.arange(len(df))

# Forecast future sales values (next 10 days)
future_days = 10
last_value = df['Sales'].iloc[-1]
forecast = []

# Generate forecast values using simple linear increment
for i in range(1, future_days + 1):
    value = last_value + (i * 5)
    forecast.append(value)

# Create future dates for forecast
future_dates = pd.date_range(start=df.index[-1], periods=future_days+1, freq='D')[1:]

# Create a DataFrame for forecasted values
forecast_df = pd.DataFrame({'Date': future_dates, 'Forecast': forecast})
forecast_df.set_index('Date', inplace=True)

# Plot actual sales and moving averages
plt.figure()
plt.plot(df.index, df['Sales'], label='Actual Sales')
plt.plot(df.index, df['Moving_Avg_5'], label='5-Day Moving Average')
plt.plot(df.index, df['Moving_Avg_10'], label='10-Day Moving Average')
plt.legend()
plt.title("Sales Trend with Moving Averages")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Plot actual sales with forecasted values
plt.figure()
plt.plot(df.index, df['Sales'], label='Actual Sales')
plt.plot(forecast_df.index, forecast_df['Forecast'], label='Forecasted Sales')
plt.legend()
plt.title("Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Plot histogram for sales distribution
plt.figure()
plt.hist(df['Sales'])
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()

# Plot box plot to identify outliers
plt.figure()
plt.boxplot(df['Sales'])
plt.title("Box Plot of Sales")
plt.show()

# Display forecasted values
print("\nForecasted Values:")
print(forecast_df)

# Final message
print("\nProcess Completed Successfully") 
