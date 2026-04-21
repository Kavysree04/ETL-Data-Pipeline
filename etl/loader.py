import mysql.connector
import logging
from config import DB_CONFIG

logger = logging.getLogger(__name__)

class Loader:
    def __init__(self):
        self.db_config = DB_CONFIG
        self.connection = None
        logger.info('Loader initialized')
    
    def _get_connection(self):
        try:
            if self.connection is None or not self.connection.is_connected():
                self.connection = mysql.connector.connect(**self.db_config)
                logger.info('DB connection established')
            return self.connection
        except mysql.connector.Error as e:
            logger.error(f'Connection failed: {str(e)}')
            raise
    
    def load(self, df, table_name='processed_data'):
        try:
            logger.info(f'Loading {len(df)} rows...')
            conn = self._get_connection()
            cursor = conn.cursor()
            columns = ', '.join(df.columns)
            placeholders = ', '.join(['%s'] * len(df.columns))
            query = f'INSERT INTO {table_name} ({columns}) VALUES ({placeholders})'
            data = [tuple(row) for row in df.values]
            cursor.executemany(query, data)
            conn.commit()
            count = cursor.rowcount
            logger.info(f'Loaded {count} rows')
            cursor.close()
            return count
        except mysql.connector.Error as e:
            logger.error(f'Load error: {str(e)}')
            raise
    
    def close_connection(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
