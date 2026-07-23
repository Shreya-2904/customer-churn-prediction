import pandas as pd

from src.logger import logger


def load_data(file_path):
    """
    Load the dataset from a CSV file.

    Args:
        file_path: Path to the CSV file.

    Returns:
        pandas.DataFrame
    """
    try:
        df = pd.read_csv(file_path)
        logger.info("Dataset loaded successfully.")
        return df
    except Exception as e:
        logger.error(f"Error loading dataset: {e}")
        raise