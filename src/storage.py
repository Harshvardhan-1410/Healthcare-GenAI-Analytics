import os
import sqlite3
import pandas as pd

DATA_PROCESSED_PATH = "data/processed/cleaned_healthcare_data.csv"
DB_PATH = "database/healthcare.db"
TABLE_NAME = "processed_healthcare_data"


def store_as_csv(df: pd.DataFrame):
    """
    Store processed data as CSV.
    """
    os.makedirs(os.path.dirname(DATA_PROCESSED_PATH), exist_ok=True)
    df.to_csv(DATA_PROCESSED_PATH, index=False)


def store_in_sqlite(df: pd.DataFrame):
    """
    Store processed data in SQLite database.
    """
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    df.to_sql(TABLE_NAME, conn, if_exists="replace", index=False)
    conn.close()
