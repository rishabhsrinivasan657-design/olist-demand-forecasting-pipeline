import pandas as pd

# 1. Load the exact files you have
df_hist = pd.read_csv('forecast_data.csv')
df_forecast = pd.read_csv('bed_bath_table_30_day_forecast.csv')

# 2. Filter historical data to just 'bed_bath_table' so it matches the forecast
df_hist = df_hist[df_hist['category'] == 'bed_bath_table'].copy()

# 3. Rename columns so they match perfectly
df_hist = df_hist[['sales_date', 'category', 'daily_revenue']]
df_hist.columns = ['Date', 'Category', 'Revenue']

df_forecast.columns = ['Date', 'Category', 'Revenue']

# 4. Add the Data_Type column so Tableau can color-code them
df_hist['Data_Type'] = 'Historical'
df_forecast['Data_Type'] = 'Forecast'

# 5. Stack them on top of each other!
final_df = pd.concat([df_hist, df_forecast])

# 6. Save the final file for Tableau
final_df.to_csv('final_tableau_data.csv', index=False)
print("✅ Successfully merged into final_tableau_data.csv!")
