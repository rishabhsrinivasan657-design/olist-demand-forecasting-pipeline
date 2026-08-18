import pandas as pd

# Load both datasets
print("Loading datasets...")
df_hist = pd.read_csv('forecast_data.csv')
df_forecast = pd.read_csv('bed_bath_table_30_day_forecast.csv')

# Standardize columns for Historical Data
# Only keep the category we forecasted to make it clean
df_hist = df_hist[df_hist['category'] == 'bed_bath_table'].copy()
df_hist = df_hist[['sales_date', 'category', 'daily_revenue']]
df_hist.columns = ['Date', 'Category', 'Historical_Revenue']

# Standardize columns for Forecast Data
# It already has Date, Category. We just rename Predicted Revenue.
df_forecast.columns = ['Date', 'Category', 'Predicted_Revenue']

# Merge them together (Outer join on Date and Category)
print("Merging data for Tableau...")
df_master = pd.merge(df_hist, df_forecast, on=['Date', 'Category'], how='outer')

# Sort by date
df_master['Date'] = pd.to_datetime(df_master['Date'])
df_master = df_master.sort_values('Date')

# Save the final master file
df_master.to_csv('tableau_master_dataset.csv', index=False)
print("✅ Created tableau_master_dataset.csv!")
