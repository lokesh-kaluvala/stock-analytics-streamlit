"""
Configuration for Stock Analytics Streamlit App
"""

# Database Configuration
DB_PATH = "stock_data.db"

# Stock Symbols - Top S&P 500 stocks (reduced for faster updates)
# For testing, use fewer symbols. For production, add more.
SYMBOLS = [
    # Top Tech Giants
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA',
    
    # Financial
    'JPM', 'V', 'MA', 'BAC', 'WFC',
    
    # Healthcare
    'UNH', 'JNJ', 'LLY', 'ABBV', 'MRK',
    
    # Consumer
    'WMT', 'HD', 'PG', 'KO', 'PEP',
    
    # Energy
    'XOM', 'CVX',
    
    # Industrials
    'BA', 'CAT', 'GE',
]

# Alternative: Full S&P 500 list (uncomment to use)
"""
SYMBOLS = [
    # Technology
    'AAPL', 'MSFT', 'GOOGL', 'GOOG', 'AMZN', 'NVDA', 'META', 'TSLA', 'AVGO', 'ORCL',
    'ADBE', 'CRM', 'CSCO', 'ACN', 'AMD', 'INTC', 'IBM', 'QCOM', 'TXN', 'INTU',
    # ... add more symbols as needed
]
"""

# Data Collection Settings
FETCH_INTERVAL = 60  # Seconds between data fetches (60 = 1 minute)
DELAY_BETWEEN_SYMBOLS = 1  # Seconds between each symbol fetch to avoid rate limiting
MAX_RETRIES = 3  # Number of retries for failed API calls

# Display Settings
AUTO_REFRESH_INTERVAL = 30  # Seconds between dashboard auto-refresh
DEFAULT_HISTORY_HOURS = 24  # Default time range for charts
MAX_HISTORY_DAYS = 7  # Maximum history to keep in database

# Performance Settings
BATCH_SIZE = 10  # Number of symbols to fetch in each batch
ENABLE_CACHING = True  # Enable Streamlit caching for better performance
