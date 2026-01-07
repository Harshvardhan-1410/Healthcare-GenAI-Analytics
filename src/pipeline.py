from src.ingestion import ingest_csv
from src.preprocessing import validate_schema, clean_and_transform
from src.storage import store_as_csv, store_in_sqlite
from src.logger import get_logger

logger = get_logger(__name__)

def run_data_pipeline(file_path: str):
    logger.info("Starting data pipeline")

    try:
        df = ingest_csv(file_path)
        logger.info("Data ingestion completed")

        valid, message, column_mapping = validate_schema(df)
        if not valid:
            logger.error(f"Schema validation failed: {message}")
            raise ValueError(message)

        logger.info("Schema validation successful")

        processed_df = clean_and_transform(df, column_mapping)
        logger.info("Data cleaning and transformation completed")

        store_as_csv(processed_df)
        store_in_sqlite(processed_df)
        logger.info("Processed data stored successfully")

        logger.info("Data pipeline completed successfully")
        return processed_df

    except Exception as e:
        logger.exception("Pipeline execution failed")
        raise
