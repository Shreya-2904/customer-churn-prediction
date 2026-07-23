from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data paths
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "customer_churn.csv"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "processed_customer_churn.csv"

# Model path
MODEL_PATH = BASE_DIR / "models" / "best_model.pkl"

# Reports
FIGURES_PATH = BASE_DIR / "reports" / "figures"
METRICS_PATH = BASE_DIR / "reports" / "metrics"

# Logs
LOG_PATH = BASE_DIR / "logs"