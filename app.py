"""
Stock Analytics Dashboard - Streamlit App
Real-time stock monitoring with interactive charts
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import time
import threading
import logging

from config import *
from database import StockDatabase
from data_fetcher import StockDataFetcher

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Stock Analytics Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .positive {
        color: #00cc00;
    }
    .negative {
        color: #ff3333;
    }
    .neutral {
        color: #666666;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize database
@st.cache_resource
def get_database():
    """Initialize and return database instance"""
    return StockDatabase(DB_PATH)

# Initialize data fetcher
@st.cache_resource
def get_fetcher():
    """Initialize and return data fetcher instance"""
    db = get_database()
    return StockDataFetcher(db)

# Background data collection
def start_background_fetcher():
    """Start background thread for data collection"""
    if 'fetcher_running' not in st.session_state:
        st.session_state.fetcher_running = False
    
    if not st.session_state.fetcher_running:
        def fetch_loop():
            db = get_database()
            fetcher = get_fetcher()
            st.session_state.fetcher_running = True
            
            while st.session_state.get('fetcher_running', False):
                try:
                    fetcher.fetch_all_symbols()
                    time.sleep(FETCH_INTERVAL)
                except Exception as e:
                    logger.error(f"Error in background fetcher: {e}")
                    time.sleep(5)
        
        thread = threading.Thread(target=fetch_loop, daemon=True)
        thread.start()
        logger.info("✅ Background data fetcher started")

def format_change(value):
    """Format change percentage with color"""
    if value > 0:
        return f'<span class="positive">+{value:.2f}%</span>'
    elif value < 0:
        return f'<span class="negative">{value:.2f}%</span>'
    else:
        return f'<span class="neutral">{value:.2f}%</span>'

def create_price_chart(df, symbol):
    """Create interactive price chart"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['price'],
        mode='lines',
        name='Price',
        line=dict(color='#1f77b4', width=2),
        fill='tozeroy',
        fillcolor='rgba(31, 119, 180, 0.1)'
    ))
    
    fig.update_layout(
        title=f'{symbol} Price History',
        xaxis_title='Time',
        yaxis_title='Price ($)',
        hovermode='x unified',
        template='plotly_white',
        height=400
    )
    
    return fig

def create_volume_chart(df, symbol):
    """Create volume bar chart"""
    fig = go.Figure()
    
    colors = ['green' if row['change_pct'] >= 0 else 'red' for _, row in df.iterrows()]
    
    fig.add_trace(go.Bar(
        x=df['timestamp'],
        y=df['volume'],
        name='Volume',
        marker_color=colors,
        opacity=0.6
    ))
    
    fig.update_layout(
        title=f'{symbol} Trading Volume',
        xaxis_title='Time',
        yaxis_title='Volume',
        template='plotly_white',
        height=300
    )
    
    return fig

def create_comparison_chart(df):
    """Create comparison chart for multiple stocks"""
    fig = px.bar(
        df,
        x='symbol',
        y='change_pct',
        color='change_pct',
        color_continuous_scale=['red', 'yellow', 'green'],
        color_continuous_midpoint=0,
        title='Stock Performance Comparison',
        labels={'change_pct': 'Change (%)', 'symbol': 'Symbol'}
    )
    
    fig.update_layout(
        height=400,
        template='plotly_white',
        showlegend=False
    )
    
    return fig

def main():
    """Main Streamlit app"""
    
    # Title
    st.title("📈 Stock Analytics Dashboard")
    st.markdown("Real-time stock monitoring and analysis")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Data collection control
        st.subheader("Data Collection")
        
        if st.button("🚀 Start Auto-Fetch", use_container_width=True):
            start_background_fetcher()
            st.success("Background fetching started!")
        
        if st.button("⏸️ Stop Auto-Fetch", use_container_width=True):
            st.session_state.fetcher_running = False
            st.info("Background fetching stopped")
        
        if st.button("🔄 Fetch Now", use_container_width=True):
            with st.spinner("Fetching latest data..."):
                fetcher = get_fetcher()
                results = fetcher.fetch_all_symbols()
                st.success(f"✅ Fetched {results['success']}/{results['total']} symbols")
        
        st.divider()
        
        # Time range selector
        st.subheader("📊 Display Options")
        time_range = st.selectbox(
            "History Range",
            options=[1, 6, 12, 24, 48, 72, 168],
            format_func=lambda x: f"{x} hours" if x < 24 else f"{x//24} days",
            index=3  # Default to 24 hours
        )
        
        auto_refresh = st.checkbox("Auto-refresh dashboard", value=True)
        if auto_refresh:
            refresh_interval = st.slider("Refresh interval (seconds)", 10, 120, 30)
        
        st.divider()
        
        # Database stats
        st.subheader("💾 Database Stats")
        db = get_database()
        stats = db.get_database_stats()
        
        st.metric("Total Records", f"{stats['total_records']:,}")
        st.metric("Tracked Symbols", stats['unique_symbols'])
        
        if stats['newest_record']:
            last_update = datetime.fromisoformat(stats['newest_record'])
            time_ago = datetime.now() - last_update
            minutes_ago = int(time_ago.total_seconds() / 60)
            st.metric("Last Update", f"{minutes_ago} min ago")
        
        if st.button("🗑️ Clear Old Data", use_container_width=True):
            deleted = db.cleanup_old_data(days=MAX_HISTORY_DAYS)
            st.info(f"Deleted {deleted} old records")
    
    # Main content
    db = get_database()
    
    # Get latest prices for all symbols
    latest_df = db.get_all_latest_prices()
    
    if latest_df.empty:
        st.warning("⚠️ No data available. Click 'Fetch Now' to collect data.")
        st.info("💡 Tip: Click 'Start Auto-Fetch' to automatically collect data in the background.")
        return
    
    # Overview metrics
    st.header("📊 Market Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        gainers = len(latest_df[latest_df['change_pct'] > 0])
        st.metric("Gainers", gainers, f"{gainers/len(latest_df)*100:.1f}%")
    
    with col2:
        losers = len(latest_df[latest_df['change_pct'] < 0])
        st.metric("Losers", losers, f"{losers/len(latest_df)*100:.1f}%")
    
    with col3:
        avg_change = latest_df['change_pct'].mean()
        st.metric("Avg Change", f"{avg_change:+.2f}%")
    
    with col4:
        total_volume = latest_df['volume'].sum()
        st.metric("Total Volume", f"{total_volume/1e9:.2f}B")
    
    # Comparison chart
    st.plotly_chart(create_comparison_chart(latest_df), use_container_width=True)
    
    # Stock tables
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔝 Top Gainers")
        top_gainers = latest_df.nlargest(10, 'change_pct')[['symbol', 'price', 'change_pct']]
        st.dataframe(
            top_gainers.style.format({'price': '${:.2f}', 'change_pct': '{:+.2f}%'}),
            hide_index=True,
            use_container_width=True
        )
    
    with col2:
        st.subheader("🔻 Top Losers")
        top_losers = latest_df.nsmallest(10, 'change_pct')[['symbol', 'price', 'change_pct']]
        st.dataframe(
            top_losers.style.format({'price': '${:.2f}', 'change_pct': '{:+.2f}%'}),
            hide_index=True,
            use_container_width=True
        )
    
    # Detailed view
    st.header("🔍 Detailed Analysis")
    
    # Symbol selector
    selected_symbol = st.selectbox(
        "Select a symbol to analyze",
        options=sorted(latest_df['symbol'].tolist()),
        index=0
    )
    
    if selected_symbol:
        # Get history
        history_df = db.get_price_history(selected_symbol, hours=time_range)
        
        if not history_df.empty:
            # Current price info
            latest = db.get_latest_price(selected_symbol)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    "Current Price",
                    f"${latest['price']:.2f}",
                    f"{latest['change_pct']:+.2f}%"
                )
            
            with col2:
                st.metric("Volume", f"{latest['volume']:,}")
            
            with col3:
                st.metric("Day High", f"${latest['high']:.2f}")
            
            with col4:
                st.metric("Day Low", f"${latest['low']:.2f}")
            
            # Charts
            st.plotly_chart(create_price_chart(history_df, selected_symbol), use_container_width=True)
            st.plotly_chart(create_volume_chart(history_df, selected_symbol), use_container_width=True)
            
            # Statistics
            stats = db.get_statistics(selected_symbol, hours=time_range)
            if stats:
                st.subheader("📈 Statistics")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Period High", f"${stats['high']:.2f}")
                    st.metric("Period Low", f"${stats['low']:.2f}")
                
                with col2:
                    st.metric("Average Price", f"${stats['average']:.2f}")
                    st.metric("Data Points", stats['data_points'])
                
                with col3:
                    st.metric(
                        "Period Change",
                        f"${stats['change']:.2f}",
                        f"{stats['change_pct']:+.2f}%"
                    )
        else:
            st.info(f"No historical data available for {selected_symbol} in the selected time range.")
    
    # Auto-refresh
    if auto_refresh:
        time.sleep(refresh_interval)
        st.rerun()

if __name__ == "__main__":
    main()
