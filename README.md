# Stock Analytics Dashboard - Streamlit Edition

A real-time stock market analytics dashboard built with Streamlit, featuring live data collection, interactive charts, and comprehensive market analysis.

## 🌟 Features

- **Real-time Data Collection**: Automatic fetching of stock prices from Yahoo Finance
- **Interactive Dashboard**: Beautiful visualizations with Plotly charts
- **Market Overview**: Track gainers, losers, and market trends
- **Detailed Analysis**: Deep dive into individual stock performance
- **Historical Data**: View price and volume history with customizable time ranges
- **Background Processing**: Optional automatic data collection in the background
- **SQLite Storage**: Lightweight database for efficient data management

## 📊 Architecture

**Simplified Architecture** (compared to original Kafka + InfluxDB version):
- **Data Collection**: `data_fetcher.py` fetches stock data from Yahoo Finance
- **Storage**: SQLite database for lightweight, portable data storage
- **API/UI**: Streamlit app provides both the interface and data access
- **Background Tasks**: Threading for continuous data collection

**Original vs. Streamlit Architecture**:
- ❌ Removed: Kafka message queue
- ❌ Removed: InfluxDB time-series database
- ❌ Removed: FastAPI backend
- ❌ Removed: React frontend
- ✅ Added: SQLite database (simpler, portable)
- ✅ Added: Streamlit dashboard (all-in-one solution)
- ✅ Added: Threading for background tasks

## 🚀 Quick Start - Local Testing

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Option 1: Run with Background Data Collection (Recommended)

This starts both the data collector and the dashboard:

```bash
# 1. Clone or download the project
cd stock-analytics-streamlit

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the Streamlit app
streamlit run app.py

# 4. Open browser to http://localhost:8501

# 5. In the dashboard sidebar:
#    - Click "🚀 Start Auto-Fetch" to begin automatic data collection
#    - Or click "🔄 Fetch Now" for manual updates
```

### Option 2: Run Data Collector Separately

For more control, run the data collector in a separate terminal:

```bash
# Terminal 1: Start data collector
python collect_data.py

# Terminal 2: Start Streamlit dashboard
streamlit run app.py
```

### Option 3: Manual Data Collection Only

If you only want to fetch data manually through the dashboard:

```bash
# 1. Start Streamlit
streamlit run app.py

# 2. Click "🔄 Fetch Now" in the sidebar whenever you want to update data
```

## 📝 Step-by-Step Local Testing Guide

### Step 1: Install Dependencies

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### Step 2: Configure Settings (Optional)

Edit `config.py` to customize:

```python
# Number of symbols to track (fewer = faster updates)
SYMBOLS = ['AAPL', 'MSFT', 'GOOGL', ...]  # Modify this list

# Data collection frequency
FETCH_INTERVAL = 60  # seconds between fetches

# History retention
MAX_HISTORY_DAYS = 7  # days of data to keep
```

### Step 3: Initial Data Collection

Before viewing the dashboard, collect some data:

```bash
# Run data collector for a few minutes
python collect_data.py

# Press Ctrl+C after collecting enough data (2-3 fetch cycles recommended)
```

### Step 4: Launch Dashboard

```bash
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`

### Step 5: Explore Features

1. **Market Overview**: See top gainers/losers and overall market sentiment
2. **Comparison Chart**: Visual comparison of all tracked stocks
3. **Detailed Analysis**: Select any symbol for in-depth charts and statistics
4. **Auto-Refresh**: Enable auto-refresh for live updates
5. **Background Fetch**: Start automatic data collection from the sidebar

## 🌐 Streamlit Cloud Deployment

### Method 1: Deploy from GitHub (Recommended)

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/stock-analytics.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your GitHub repository
   - Set main file path: `app.py`
   - Click "Deploy"

3. **Important Notes**:
   - The database file (`stock_data.db`) will reset on each deployment
   - Use the "Start Auto-Fetch" button to begin collecting data after deployment
   - Data persists during the session but may be lost on app restarts

### Method 2: Deploy with Pre-populated Data

To deploy with existing data:

1. Collect data locally first:
   ```bash
   python collect_data.py
   # Let it run for several hours to collect substantial data
   ```

2. **Include database in deployment**:
   - Remove `*.db` from `.gitignore`
   - Commit the `stock_data.db` file
   - Push to GitHub
   - Deploy as above

   **Warning**: Database files can be large. Streamlit Cloud has storage limits.

### Method 3: Scheduled Data Collection

For continuous data without manual intervention:

1. **Use Streamlit's autorefresh**:
   - Enable "Auto-refresh dashboard" in sidebar
   - Click "Start Auto-Fetch"
   - Keep the browser tab open

2. **Alternative: External Scheduler**:
   - Use GitHub Actions to run `collect_data.py` periodically
   - Store data in external database (e.g., Supabase, PlanetScale)
   - Modify `database.py` to connect to external DB

## ⚙️ Configuration Options

### Symbol Selection

Edit `SYMBOLS` list in `config.py`:

```python
# Quick testing (5 symbols)
SYMBOLS = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']

# Medium (30 symbols) - default configuration
SYMBOLS = [
    'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA',
    'JPM', 'V', 'MA', 'BAC', 'WFC',
    # ... see config.py for full list
]

# Full S&P 500 (500+ symbols) - slower but comprehensive
# See commented section in config.py
```

### Data Collection Frequency

```python
# Fast updates (1 minute) - for few symbols
FETCH_INTERVAL = 60

# Standard (5 minutes) - for 30-50 symbols  
FETCH_INTERVAL = 300

# Slow (15 minutes) - for 100+ symbols to avoid rate limits
FETCH_INTERVAL = 900
```

### Rate Limiting

Yahoo Finance has rate limits. Adjust these to avoid errors:

```python
DELAY_BETWEEN_SYMBOLS = 1  # Seconds between each symbol
BATCH_SIZE = 10  # Process in smaller batches
```

## 🔧 Troubleshooting

### Issue: "No data available"

**Solution**: 
```bash
# Run data collector first
python collect_data.py
# Wait 2-3 minutes, then stop with Ctrl+C
# Start dashboard
streamlit run app.py
```

### Issue: Rate limiting errors

**Solution**: Increase delays in `config.py`:
```python
DELAY_BETWEEN_SYMBOLS = 2  # Increase from 1 to 2
FETCH_INTERVAL = 300  # Increase interval
```

### Issue: Database locked errors

**Solution**: 
- Only run one data collector at a time
- Restart both collector and dashboard
- Delete `stock_data.db` and start fresh

### Issue: Slow dashboard loading

**Solution**:
- Reduce number of symbols in `config.py`
- Decrease history range in dashboard
- Clear old data: click "Clear Old Data" in sidebar

### Issue: Memory errors on Streamlit Cloud

**Solution**:
- Reduce `SYMBOLS` list to top 20-30 stocks
- Decrease `MAX_HISTORY_DAYS` to 2-3 days
- Set `FETCH_INTERVAL` to 300 seconds or more

## 📊 Sample Usage Scenarios

### Scenario 1: Quick Demo (5 minutes)

```bash
# 1. Install
pip install -r requirements.txt

# 2. Collect sample data
timeout 120 python collect_data.py  # Runs for 2 minutes

# 3. View dashboard
streamlit run app.py
```

### Scenario 2: Day Trading Monitor

```bash
# Configure for fast updates
# Edit config.py: SYMBOLS = top 10 stocks you're watching
# Set FETCH_INTERVAL = 60

# Run continuously
python collect_data.py &  # Background
streamlit run app.py
```

### Scenario 3: Long-term Analysis

```bash
# Configure for comprehensive tracking
# Edit config.py: Use full S&P 500 list
# Set FETCH_INTERVAL = 900
# Set MAX_HISTORY_DAYS = 30

# Run data collector continuously
nohup python collect_data.py &

# Access dashboard anytime
streamlit run app.py
```

## 📁 Project Structure

```
stock-analytics-streamlit/
├── app.py                 # Main Streamlit dashboard
├── data_fetcher.py        # Stock data collection logic
├── database.py            # SQLite database operations
├── config.py              # Configuration settings
├── collect_data.py        # Standalone data collector
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── .streamlit/
│   └── config.toml       # Streamlit configuration
├── stock_data.db         # SQLite database (created at runtime)
└── README.md             # This file
```

## 🆚 Comparison: Original vs. Streamlit Version

| Feature | Original (Kafka + InfluxDB) | Streamlit Version |
|---------|----------------------------|-------------------|
| **Backend** | FastAPI | Built into Streamlit |
| **Frontend** | React + Vite | Streamlit |
| **Message Queue** | Kafka | In-memory/Threading |
| **Database** | InfluxDB | SQLite |
| **Deployment** | Requires Docker | Single Python app |
| **Setup Complexity** | High (multiple services) | Low (pip install) |
| **Scalability** | High (distributed) | Medium (single machine) |
| **Best For** | Production systems | Demos, prototypes, small teams |

## 🔒 Security Notes

**For Production Deployment**:
- Don't commit `stock_data.db` to public repositories
- Use environment variables for sensitive configs
- Add authentication (Streamlit auth or reverse proxy)
- Rate limit API calls
- Monitor data collection costs

## 📈 Performance Tips

1. **Start Small**: Test with 5-10 symbols before scaling up
2. **Adjust Intervals**: Longer intervals = more reliable for many symbols
3. **Clean Old Data**: Run cleanup regularly to keep database size manageable
4. **Cache Wisely**: Streamlit caching is already optimized in the app
5. **Monitor Resources**: Check CPU/memory if running continuously

## 🤝 Contributing

Feel free to:
- Add more symbols to track
- Create new visualization types
- Add technical indicators (RSI, MACD, etc.)
- Improve error handling
- Add export functionality (CSV, Excel)

## 📄 License

This project is provided as-is for educational and personal use.

## 🙏 Acknowledgments

- Yahoo Finance for stock data API (via yfinance)
- Streamlit for the amazing dashboard framework
- Plotly for interactive charting

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review Streamlit documentation: https://docs.streamlit.io
3. Check yfinance documentation: https://github.com/ranaroussi/yfinance

---

**Happy Trading! 📈💹**
