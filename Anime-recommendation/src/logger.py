import logging
from datetime import datetime
import os
import sys

LOG_FILE_NAME = f"log_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

LOG_FILE_PATH = os.path.join(os.getcwd(), 'logs', LOG_FILE_NAME)

os.makedirs(os.path.dirname(LOG_FILE_PATH), exist_ok=True)

LOGS_FILE_PATH = os.path.join(LOG_FILE_PATH, LOG_FILE_NAME)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(module)s - %(lineno)d - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler(LOGS_FILE_PATH), logging.StreamHandler(sys.stdout)]
)

logging = logging.getLogger('anime-project')
