import logging
from pathlib import Path

from src.config import LOG_PATH

# Create logs directory if it doesn't exist
LOG_PATH.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_PATH / "project.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)