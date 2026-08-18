import pandas as pd
from sqlalchemy import create_engine
import os
import glob

# Database connection parameters
# Assuming default Postgres.app setup: username matches macOS username, no password, localhost:5432
# The database name also defaults to the macOS username
import urllib.parse
DB_USER = "postgres"
DB_PASS = urllib.parse.quote_plus("Rishith@007")
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "postgres"

# Create SQLAlchemy engine
engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

# Path to CSV files
csv_path = "/Users/rishabhsrinivasan/Desktop/Projects/BA_Analytics/olist_project/data/raw/*.csv"

def ingest_data():
    csv_files = glob.glob(csv_path)
    if not csv_files:
        print("No CSV files found in the specified path.")
        return

    for file in csv_files:
        # Extract table name from filename (e.g., olist_customers_dataset.csv -> olist_customers_dataset)
        table_name = os.path.basename(file).replace('.csv', '')
        print(f"Reading {file}...")
        
        # Read CSV in chunks for memory efficiency
        chunksize = 50000
        for i, chunk in enumerate(pd.read_csv(file, chunksize=chunksize)):
            # If it's the first chunk, replace the table. Otherwise, append.
            if_exists = 'replace' if i == 0 else 'append'
            
            chunk.to_sql(table_name, engine, if_exists=if_exists, index=False)
            print(f"  Inserted chunk {i+1} into {table_name}")
            
    print("All data ingested successfully!")

if __name__ == "__main__":
    ingest_data()
