import pandas as pd
from src.logger import get_logger

logger = get_logger(__name__)

# Canonical healthcare schema with alternatives
CANONICAL_COLUMNS = {
    "age": ["age"],
    "gender": ["gender", "sex"],
    "diagnosis": [
        "diagnosis",
        "condition",
        "medication",
        "medications",
        "medicine",
        "medicines",
        "drug",
        "drugs",
        "prescription",
        "prescribed_medication"
    ]
}

def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Normalizing column names")
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def validate_schema(df: pd.DataFrame):
    logger.info("Starting schema validation")

    df = normalize_columns(df)

    missing = []
    column_mapping = {}

    for canonical, alternatives in CANONICAL_COLUMNS.items():
        found = None
        for alt in alternatives:
            if alt in df.columns:
                found = alt
                break

        if not found:
            missing.append(canonical)
        else:
            column_mapping[canonical] = found

    if missing:
        logger.warning(f"Missing required logical columns: {missing}")
        return False, f"Missing required logical columns: {missing}", None

    logger.info("Schema validation successful")
    return True, "Schema validation successful", column_mapping


def clean_and_transform(df: pd.DataFrame, column_mapping: dict) -> pd.DataFrame:
    logger.info("Starting data cleaning and transformation")

    df = normalize_columns(df)

    # Invert mapping: actual -> canonical
    rename_mapping = {v: k for k, v in column_mapping.items()}
    df.rename(columns=rename_mapping, inplace=True)

    # Drop rows with missing critical values
    df.dropna(subset=["age", "gender", "diagnosis"], inplace=True)

    # Convert age to numeric
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df.dropna(subset=["age"], inplace=True)

    # Remove unrealistic ages
    df = df[(df["age"] > 0) & (df["age"] < 120)]

    # Normalize categorical columns
    df["gender"] = df["gender"].astype(str).str.strip().str.lower()
    df["diagnosis"] = df["diagnosis"].astype(str).str.strip().str.lower()

    logger.info("Data cleaning and transformation completed")
    return df
