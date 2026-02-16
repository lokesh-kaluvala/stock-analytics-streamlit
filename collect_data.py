#!/usr/bin/env python3
"""
Standalone data collector script
Run this separately from Streamlit to collect data continuously
"""
import logging
from data_fetcher import main

if __name__ == "__main__":
    print("=" * 60)
    print("📊 Stock Data Collector")
    print("=" * 60)
    print("\nThis script will continuously fetch stock data.")
    print("Press Ctrl+C to stop.\n")
    print("=" * 60)
    
    main()
