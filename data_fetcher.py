"""
Stock data fetcher using yfinance
"""
import time
import yfinance as yf
from datetime import datetime
from typing import Dict, Optional
import logging
from config import *
from database import StockDatabase

logger = logging.getLogger(__name__)

class StockDataFetcher:
    def __init__(self, db: StockDatabase):
        self.db = db
        self.prev_prices = {}
    
    def fetch_stock_data(self, symbol: str) -> Optional[Dict]:
        """Fetch current data for a single stock symbol"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period="1d", interval="1m")
            
            if hist.empty:
                logger.warning(f"⚠️ No data returned for {symbol}")
                return None
            
            latest = hist.iloc[-1]
            current_price = float(latest['Close'])
            
            # Calculate percent change from previous fetch
            prev = self.prev_prices.get(symbol, current_price)
            change_pct = ((current_price - prev) / prev * 100) if prev > 0 else 0
            self.prev_prices[symbol] = current_price
            
            data = {
                "symbol": symbol,
                "timestamp": datetime.now().isoformat(),
                "price": current_price,
                "volume": int(latest['Volume']),
                "open": float(latest['Open']),
                "high": float(latest['High']),
                "low": float(latest['Low']),
                "change_pct": float(change_pct)
            }
            
            return data
            
        except Exception as e:
            logger.error(f"❌ Error fetching {symbol}: {e}")
            return None
    
    def fetch_all_symbols(self, symbols: list = None) -> Dict[str, int]:
        """
        Fetch data for all symbols and save to database
        Returns: Dict with success/failure counts
        """
        if symbols is None:
            symbols = SYMBOLS
        
        success_count = 0
        error_count = 0
        
        logger.info(f"🔄 Fetching data for {len(symbols)} symbols...")
        
        for i, symbol in enumerate(symbols, 1):
            try:
                data = self.fetch_stock_data(symbol)
                
                if data:
                    # Save to database
                    if self.db.insert_stock_data(data):
                        success_count += 1
                        
                        arrow = "📈" if data['change_pct'] > 0 else ("📉" if data['change_pct'] < 0 else "➡️")
                        logger.info(
                            f"{arrow} [{i}/{len(symbols)}] {symbol}: "
                            f"${data['price']:.2f} ({data['change_pct']:+.2f}%)"
                        )
                    else:
                        error_count += 1
                else:
                    error_count += 1
                
                # Delay to avoid rate limiting (except for last symbol)
                if i < len(symbols):
                    time.sleep(DELAY_BETWEEN_SYMBOLS)
                    
            except Exception as e:
                logger.error(f"❌ Error processing {symbol}: {e}")
                error_count += 1
        
        logger.info(
            f"✅ Batch complete: {success_count} successful, "
            f"{error_count} errors"
        )
        
        return {
            'success': success_count,
            'errors': error_count,
            'total': len(symbols)
        }
    
    def run_continuous(self, interval: int = FETCH_INTERVAL):
        """
        Run continuous data collection
        This is for standalone script usage, not for Streamlit
        """
        logger.info(f"🚀 Starting continuous data collection")
        logger.info(f"📊 Tracking {len(SYMBOLS)} symbols")
        logger.info(f"⏱️ Update interval: {interval} seconds")
        
        iteration = 0
        
        try:
            while True:
                iteration += 1
                logger.info(f"\n{'='*60}")
                logger.info(f"🔄 Iteration #{iteration}")
                logger.info(f"{'='*60}")
                
                start_time = time.time()
                
                # Fetch all symbols
                results = self.fetch_all_symbols()
                
                # Cleanup old data periodically (every 10 iterations)
                if iteration % 10 == 0:
                    self.db.cleanup_old_data(days=MAX_HISTORY_DAYS)
                
                elapsed = time.time() - start_time
                logger.info(f"⏱️ Fetch time: {elapsed:.1f}s")
                
                # Wait for next iteration
                wait_time = max(0, interval - elapsed)
                if wait_time > 0:
                    logger.info(f"⏳ Waiting {wait_time:.1f}s until next fetch...\n")
                    time.sleep(wait_time)
                    
        except KeyboardInterrupt:
            logger.info("\n🛑 Stopping data collection (Ctrl+C)")
        except Exception as e:
            logger.error(f"❌ Fatal error: {e}")
            raise


def main():
    """Run standalone data fetcher"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    db = StockDatabase(DB_PATH)
    fetcher = StockDataFetcher(db)
    fetcher.run_continuous()


if __name__ == "__main__":
    main()
