import logging
import logging.handlers
import os
from datetime import datetime
from config import LOG_CONFIG, PIPELINE_CONFIG
from etl.extractor import Extractor
from etl.transformer import Transformer
from etl.loader import Loader

def setup_logging():
    os.makedirs('logs', exist_ok=True)
    logger = logging.getLogger('ETL_Pipeline')
    logger.setLevel(logging.INFO)
    handler = logging.FileHandler('logs/pipeline.log')
    formatter = logging.Formatter(LOG_CONFIG['format'])
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    return logger

def run_pipeline():
    logger = setup_logging()
    logger.info('Starting ETL Pipeline')
    try:
        logger.info('Extracting data...')
        extractor = Extractor()
        df = extractor.extract_sample_data()
        logger.info(f'Extracted {len(df)} records')
        
        logger.info('Transforming data...')
        transformer = Transformer()
        df_transformed = transformer.transform(df)
        logger.info(f'Transformed {len(df_transformed)} records')
        
        logger.info('Loading data...')
        loader = Loader()
        rows_loaded = loader.load(df_transformed)
        logger.info(f'Loaded {rows_loaded} records')
        return True
    except Exception as e:
        logger.error(f'Failed: {str(e)}', exc_info=True)
        return False

if __name__ == '__main__':
    success = run_pipeline()
    exit(0 if success else 1)
