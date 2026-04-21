import pandas as pd
import logging
import os

logger = logging.getLogger(__name__)

class Extractor:
    def __init__(self, encoding='utf-8', delimiter=','):
        self.encoding = encoding
        self.delimiter = delimiter
        logger.info('Extractor initialized')
    
    def extract_csv(self, file_path):
        try:
            logger.info(f'Extracting: {file_path}')
            if not os.path.exists(file_path):
                raise FileNotFoundError(f'File not found: {file_path}')
            df = pd.read_csv(file_path, encoding=self.encoding, delimiter=self.delimiter)
            logger.info(f'Extracted {len(df)} rows')
            return df
        except Exception as e:
            logger.error(f'Error: {str(e)}')
            raise
    
    def extract_sample_data(self):
        logger.info('Generating sample data...')
        sample_data = {
            'employee_id': [1001, 1002, 1003, 1004, 1005],
            'name': ['John Doe', 'Jane Smith', 'Mike Johnson', 'Sarah Williams', 'David Brown'],
            'department': ['Sales', 'IT', 'HR', 'Sales', 'IT'],
            'salary': [50000, 65000, 45000, 52000, 68000],
            'joining_date': ['2020-01-15', '2019-06-20', '2021-03-10', '2020-05-25', '2018-11-30'],
            'product': ['Widget A', 'Widget B', 'Widget A', 'Widget C', 'Widget B'],
            'sales_amount': [15000, 22000, 18000, 25000, 30000],
            'region': ['North', 'East', 'West', 'North', 'East']
        }
        df = pd.DataFrame(sample_data)
        logger.info(f'Generated {len(df)} rows')
        return df
