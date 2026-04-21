import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'password'),
    'database': os.getenv('DB_NAME', 'etl_pipeline_db'),
    'port': 3306
}

PIPELINE_CONFIG = {
    'input_path': 'data/',
    'output_path': 'data/output/',
    'log_path': 'logs/'
}

LOG_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'logs/pipeline.log',
}
