"""
Database handler for stock data using SQLite
"""
import sqlite3
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)

class StockDatabase:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path, check_same_thread=False)
    
    def init_database(self):
        """Initialize database schema"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create stock_data table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS stock_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                symbol TEXT NOT NULL,
                timestamp TIMESTAMP NOT NULL,
                price REAL NOT NULL,
                volume INTEGER,
                open REAL,
                high REAL,
                low REAL,
                change_pct REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create indexes for better query performance
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_symbol_timestamp 
            ON stock_data(symbol, timestamp DESC)
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_timestamp 
            ON stock_data(timestamp DESC)
        """)
        
        conn.commit()
        conn.close()
        logger.info(f"✅ Database initialized: {self.db_path}")
    
    def insert_stock_data(self, data: Dict):
        """Insert a single stock data point"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO stock_data 
                (symbol, timestamp, price, volume, open, high, low, change_pct)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                data['symbol'],
                data['timestamp'],
                data['price'],
                data['volume'],
                data['open'],
                data['high'],
                data['low'],
                data['change_pct']
            ))
            conn.commit()
            return True
        except Exception as e:
            logger.error(f"Error inserting data for {data.get('symbol')}: {e}")
            return False
        finally:
            conn.close()
    
    def get_latest_price(self, symbol: str) -> Optional[Dict]:
        """Get the most recent price for a symbol"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT symbol, timestamp, price, volume, open, high, low, change_pct
            FROM stock_data
            WHERE symbol = ?
            ORDER BY timestamp DESC
            LIMIT 1
        """, (symbol,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'symbol': row[0],
                'timestamp': row[1],
                'price': row[2],
                'volume': row[3],
                'open': row[4],
                'high': row[5],
                'low': row[6],
                'change_pct': row[7]
            }
        return None
    
    def get_all_latest_prices(self) -> pd.DataFrame:
        """Get the most recent price for all symbols"""
        conn = self.get_connection()
        
        query = """
            WITH ranked_data AS (
                SELECT 
                    symbol, timestamp, price, volume, open, high, low, change_pct,
                    ROW_NUMBER() OVER (PARTITION BY symbol ORDER BY timestamp DESC) as rn
                FROM stock_data
            )
            SELECT symbol, timestamp, price, volume, open, high, low, change_pct
            FROM ranked_data
            WHERE rn = 1
            ORDER BY symbol
        """
        
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df
    
    def get_price_history(self, symbol: str, hours: int = 24) -> pd.DataFrame:
        """Get price history for a symbol"""
        conn = self.get_connection()
        
        cutoff_time = datetime.now() - timedelta(hours=hours)
        
        query = """
            SELECT timestamp, price, volume, open, high, low, change_pct
            FROM stock_data
            WHERE symbol = ? AND timestamp >= ?
            ORDER BY timestamp ASC
        """
        
        df = pd.read_sql_query(query, conn, params=(symbol, cutoff_time))
        conn.close()
        
        if not df.empty:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        return df
    
    def get_statistics(self, symbol: str, hours: int = 24) -> Optional[Dict]:
        """Get statistical analysis for a symbol"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cutoff_time = datetime.now() - timedelta(hours=hours)
        
        cursor.execute("""
            SELECT 
                COUNT(*) as data_points,
                MIN(price) as low,
                MAX(price) as high,
                AVG(price) as average,
                (SELECT price FROM stock_data WHERE symbol = ? ORDER BY timestamp DESC LIMIT 1) as current,
                (SELECT price FROM stock_data WHERE symbol = ? AND timestamp >= ? ORDER BY timestamp ASC LIMIT 1) as start_price
            FROM stock_data
            WHERE symbol = ? AND timestamp >= ?
        """, (symbol, symbol, cutoff_time, symbol, cutoff_time))
        
        row = cursor.fetchone()
        conn.close()
        
        if row and row[0] > 0:
            current = row[4] or 0
            start = row[5] or current
            change = current - start
            change_pct = (change / start * 100) if start > 0 else 0
            
            return {
                'symbol': symbol,
                'period_hours': hours,
                'data_points': row[0],
                'low': row[1],
                'high': row[2],
                'average': row[3],
                'current': current,
                'change': change,
                'change_pct': change_pct
            }
        return None
    
    def cleanup_old_data(self, days: int = 7):
        """Remove data older than specified days"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cutoff_time = datetime.now() - timedelta(days=days)
        
        cursor.execute("""
            DELETE FROM stock_data
            WHERE timestamp < ?
        """, (cutoff_time,))
        
        deleted_count = cursor.rowcount
        conn.commit()
        conn.close()
        
        if deleted_count > 0:
            logger.info(f"🗑️ Cleaned up {deleted_count} old records")
        
        return deleted_count
    
    def get_database_stats(self) -> Dict:
        """Get database statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM stock_data")
        total_records = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(DISTINCT symbol) FROM stock_data")
        unique_symbols = cursor.fetchone()[0]
        
        cursor.execute("SELECT MIN(timestamp), MAX(timestamp) FROM stock_data")
        time_range = cursor.fetchone()
        
        conn.close()
        
        return {
            'total_records': total_records,
            'unique_symbols': unique_symbols,
            'oldest_record': time_range[0],
            'newest_record': time_range[1]
        }
