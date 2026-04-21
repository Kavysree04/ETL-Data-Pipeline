import pandas as pd
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class Transformer:
    def __init__(self):
        logger.info('Transformer initialized')
    
    def transform(self, df):
        try:
            logger.info('Transforming data...')
            df = self._validate_data(df)
            df = self._handle_missing_values(df)
            df = self._clean_data(df)
            df = self._convert_data_types(df)
            df = self._add_computed_columns(df)
            logger.info(f'Transformation complete: {len(df)} rows')
            return df
        except Exception as e:
            logger.error(f'Error: {str(e)}')
            raise
    
    def _validate_data(self, df):
        if df is None or len(df) == 0:
            raise ValueError('DataFrame is empty')
        return df
    
    def _handle_missing_values(self, df):
        numeric_cols = df.select_dtypes(include=['number']).columns
        df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
        string_cols = df.select_dtypes(include=['object']).columns
        df[string_cols] = df[string_cols].fillna('Unknown')
        return df
    
    def _clean_data(self, df):
        string_cols = df.select_dtypes(include=['object']).columns
        for col in string_cols:
            df[col] = df[col].str.strip()
        for col in ['department', 'product', 'region']:
            if col in df.columns:
                df[col] = df[col].str.lower()
        df = df.drop_duplicates()
        return df
    
    def _convert_data_types(self, df):
        date_cols = ['joining_date']
        for col in date_cols:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors='coerce')
        numeric_cols = ['salary', 'sales_amount']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        return df
    
    def _add_computed_columns(self, df):
        if 'salary' in df.columns:
            df['salary_range'] = pd.cut(df['salary'], bins=[0, 50000, 65000, float('inf')], labels=['Low', 'Medium', 'High'])
        if 'sales_amount' in df.columns and 'department' in df.columns:
            df['bonus'] = df.apply(lambda row: row['sales_amount'] * 0.1 if row['department'] == 'sales' else 0, axis=1)
        df['processed_at'] = datetime.now()
        return df
