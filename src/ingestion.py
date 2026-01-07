import pandas as pd
from src.logger import get_logger

logger = get_logger(__name__)

def ingest_csv(file_path):
    try:
        logger.info(f"Reading CSV file: {file_path}")
        df = pd.read_csv(file_path)
        return df
    except Exception as e:
        logger.exception("CSV ingestion failed")
        raise RuntimeError(f"Error while reading CSV file: {e}")
