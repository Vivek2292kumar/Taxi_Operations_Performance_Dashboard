import sqlite3
import pandas as pd

# Read your Excel file
excel_path = r'data_export.xlsx'
df = pd.read_excel(excel_path)

# Connect to SQLite database (creates one if not exists)
conn = sqlite3.connect("taxi_data.db")

# Save data to database table
df.to_sql("taxi_trips", conn, if_exists="replace", index=False)

conn.close()

print("Database 'taxi_data.db' created successfully!")
