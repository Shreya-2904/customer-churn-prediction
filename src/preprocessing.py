import pandas as pd

from src.logger import logger
from src.config import PROCESSED_DATA_PATH


def validate_data(df: pd.DataFrame):
    logger.info("Starting data validation...")

    print("\n" + "=" * 60)
    print("DATA VALIDATION REPORT")
    print("=" * 60)

    print(f"\nShape: {df.shape}")

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nDuplicate Rows")
    print(df.duplicated().sum())

    print("\nData Types")
    print(df.dtypes)


def clean_data(df: pd.DataFrame):
    """
    Clean the dataset.
    """

    logger.info("Starting data cleaning...")

    # Replace blank spaces with NaN
    df["TotalCharges"] = df["TotalCharges"].replace(" ", pd.NA)

    # Convert to numeric
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    # Check missing values after conversion
    print("\nMissing values after conversion:")
    print(df.isnull().sum())

    # Drop rows with missing TotalCharges
    df.dropna(inplace=True)

    # Remove customerID (not useful for prediction)
    df.drop(columns=["customerID"], inplace=True)

    # Save cleaned data
    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DATA_PATH, index=False)

    logger.info("Data cleaning completed.")

    return df