import sqlite3
import pandas as pd

conn = sqlite3.connect("database/healthcare.db")
df = pd.read_sql("SELECT * FROM processed_healthcare_data", conn)
conn.close()

print(df.head())
