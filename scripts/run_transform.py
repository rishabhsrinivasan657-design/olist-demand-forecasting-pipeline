import sqlalchemy
import urllib.parse

# Database connection
DB_USER = "postgres"
DB_PASS = urllib.parse.quote_plus("Rishith@007")
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "postgres"

engine = sqlalchemy.create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}', isolation_level="AUTOCOMMIT")

# Read SQL script
with open('transform_data.sql', 'r') as f:
    sql_script = f.read()

# Execute each statement (split by semicolon)
with engine.connect() as con:
    for statement in sql_script.split(';'):
        if statement.strip():
            print(f"Executing: {statement.strip()[:50]}...")
            con.execute(sqlalchemy.text(statement))

print("Data transformation completed successfully!")
