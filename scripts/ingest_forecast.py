import pandas as pd
import sqlalchemy
import urllib.parse

# Database connection
DB_USER = "postgres"
DB_PASS = urllib.parse.quote_plus("Rishith@007")
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "postgres"

engine = sqlalchemy.create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

print("Loading forecast CSV...")
df = pd.read_csv('bed_bath_table_30_day_forecast.csv')

# Push it to Postgres!
df.to_sql('sales_forecasts', engine, if_exists='replace', index=False)
print("✅ Forecast successfully loaded into the database as table: 'sales_forecasts'!")
