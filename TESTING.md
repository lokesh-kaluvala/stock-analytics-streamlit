# Testing Guide - Stock Analytics Dashboard

This guide provides step-by-step instructions for testing the Stock Analytics Dashboard both locally and on Streamlit Cloud.

## 🧪 Local Testing

### Test 1: Quick Functionality Test (5 minutes)

**Objective**: Verify that the basic system works

**Steps**:

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   **Expected**: All packages install without errors

2. **Collect sample data**
   ```bash
   python collect_data.py
   ```
   
   **Expected**: 
   - See messages like "📈 AAPL: $150.25 (+1.23%)"
   - Data for all configured symbols
   - No error messages
   
   **Action**: Let it run for 2 complete fetch cycles (~2-3 minutes), then Ctrl+C

3. **Verify database creation**
   ```bash
   ls -lh stock_data.db  # Mac/Linux
   dir stock_data.db     # Windows
   ```
   
   **Expected**: Database file exists and is > 0 bytes

4. **Launch dashboard**
   ```bash
   streamlit run app.py
   ```
   
   **Expected**:
   - Browser opens to http://localhost:8501
   - Dashboard displays with data
   - No error messages in console

5. **Verify dashboard features**
   - Check "Market Overview" section shows metrics
   - Verify "Top Gainers" and "Top Losers" tables have data
   - Select a stock from dropdown
   - Verify charts display

**Success Criteria**: All features work, charts display, no errors

---

### Test 2: Background Data Collection (10 minutes)

**Objective**: Test automatic data collection feature

**Steps**:

1. **Start fresh**
   ```bash
   rm stock_data.db  # Delete existing database
   streamlit run app.py
   ```

2. **Enable auto-fetch**
   - Open dashboard in browser
   - Click "🚀 Start Auto-Fetch" in sidebar
   - Wait 2-3 minutes

3. **Verify data appears**
   - Initially shows "No data available"
   - After 60-120 seconds, data should appear
   - Click "🔄 Fetch Now" for immediate update

4. **Monitor updates**
   - Enable "Auto-refresh dashboard"
   - Set refresh interval to 30 seconds
   - Watch metrics update automatically

**Success Criteria**: 
- Background fetching works without manual intervention
- Dashboard updates automatically
- No memory leaks or crashes

---

### Test 3: Historical Data and Charts (15 minutes)

**Objective**: Test data accumulation and visualization

**Steps**:

1. **Run collector for extended period**
   ```bash
   # Terminal 1
   python collect_data.py
   # Let run for 10-15 minutes (collect ~10-15 data points per symbol)
   ```

2. **Launch dashboard**
   ```bash
   # Terminal 2
   streamlit run app.py
   ```

3. **Test time ranges**
   - Change "History Range" dropdown
   - Test: 1 hour, 6 hours, 24 hours
   - Verify charts update accordingly

4. **Test detailed analysis**
   - Select different symbols from dropdown
   - Verify:
     - Price chart displays
     - Volume chart displays
     - Statistics section shows correct calculations
     - All metrics are reasonable

5. **Test comparison chart**
   - Verify bar chart shows all symbols
   - Colors indicate positive (green) and negative (red) performance

**Success Criteria**:
- Charts render correctly
- Different time ranges work
- All symbols can be analyzed
- Statistics are accurate

---

### Test 4: Error Handling (10 minutes)

**Objective**: Verify system handles errors gracefully

**Steps**:

1. **Test with no data**
   ```bash
   rm stock_data.db
   streamlit run app.py
   ```
   
   **Expected**: Warning message "No data available"

2. **Test invalid symbol**
   - Edit `config.py`
   - Add fake symbol: `SYMBOLS = ['AAPL', 'FAKE123', 'MSFT']`
   - Run collector
   
   **Expected**: Error logged but other symbols continue

3. **Test rate limiting**
   - Edit `config.py`: `DELAY_BETWEEN_SYMBOLS = 0`
   - Run collector with many symbols
   
   **Expected**: Some errors but system continues

4. **Test database recovery**
   - While collector running, delete `stock_data.db`
   
   **Expected**: Errors logged, collector continues when DB recreated

**Success Criteria**: 
- System handles errors without crashing
- Helpful error messages displayed
- Partial failures don't stop entire system

---

### Test 5: Performance Test (20 minutes)

**Objective**: Test with larger datasets

**Steps**:

1. **Configure for stress test**
   ```python
   # Edit config.py
   SYMBOLS = [...100 symbols...]  # Use top 100 S&P stocks
   FETCH_INTERVAL = 300  # 5 minutes
   ```

2. **Run extended collection**
   ```bash
   python collect_data.py
   # Run for 1 hour (12 fetch cycles)
   ```

3. **Test dashboard performance**
   - Load dashboard
   - Measure page load time
   - Test responsiveness of dropdowns and charts
   - Check memory usage

4. **Test cleanup function**
   - Click "🗑️ Clear Old Data" in sidebar
   - Verify old records are deleted
   - Check database size reduced

**Success Criteria**:
- Dashboard loads in < 5 seconds with 100 symbols
- UI remains responsive
- Memory usage stable
- Cleanup function works

---

## ☁️ Streamlit Cloud Testing

### Test 6: Basic Cloud Deployment (15 minutes)

**Objective**: Deploy to Streamlit Cloud

**Prerequisites**:
- GitHub account
- Code pushed to GitHub repository

**Steps**:

1. **Prepare repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/stock-analytics.git
   git push -u origin main
   ```

2. **Deploy to Streamlit Cloud**
   - Go to https://share.streamlit.io
   - Sign in with GitHub
   - Click "New app"
   - Select repository
   - Main file: `app.py`
   - Click "Deploy"

3. **Wait for deployment** (~2-5 minutes)

4. **Test deployed app**
   - Initially shows "No data available" (expected)
   - Click "🚀 Start Auto-Fetch"
   - Wait 60-120 seconds
   - Verify data appears
   - Test all features

**Success Criteria**:
- App deploys without errors
- All features work in cloud
- Data collection works
- Charts render correctly

---

### Test 7: Cloud Performance (30 minutes)

**Objective**: Test sustained operation on Streamlit Cloud

**Steps**:

1. **Start background collection**
   - Enable "Start Auto-Fetch"
   - Enable "Auto-refresh dashboard"

2. **Leave app running**
   - Keep browser tab open
   - Leave for 30 minutes

3. **Monitor behavior**
   - Check if data continues to collect
   - Verify no memory errors
   - Check for any app restarts

4. **Test after idle period**
   - Close browser
   - Wait 10 minutes
   - Reopen app
   - Verify data persisted (or reset, depending on Streamlit Cloud behavior)

**Success Criteria**:
- App remains stable during sustained use
- Data collection continues
- No unexpected restarts

---

### Test 8: Cloud with Pre-loaded Data (20 minutes)

**Objective**: Deploy with existing database

**Steps**:

1. **Collect data locally**
   ```bash
   python collect_data.py
   # Run for 2 hours to build substantial dataset
   ```

2. **Prepare for deployment**
   ```bash
   # Edit .gitignore - remove or comment out:
   # *.db
   
   git add stock_data.db
   git commit -m "Add pre-loaded data"
   git push
   ```

3. **Redeploy on Streamlit Cloud**
   - Go to app settings
   - Click "Reboot app"
   - Or trigger redeployment

4. **Verify pre-loaded data**
   - App should show data immediately
   - Check database stats in sidebar
   - Verify historical data available

**Success Criteria**:
- Pre-loaded database works
- Historical data available immediately
- All features work with existing data

---

## 🐛 Common Issues and Solutions

### Issue: "ModuleNotFoundError"
**Solution**: 
```bash
pip install -r requirements.txt
```

### Issue: "No data available" persists
**Solution**:
```bash
# Manually run collector first
python collect_data.py
# Then start dashboard
```

### Issue: Charts not rendering
**Solution**:
- Check browser console for errors
- Try different browser (Chrome recommended)
- Clear browser cache

### Issue: "Database locked"
**Solution**:
- Stop all running scripts
- Delete `stock_data.db`
- Start fresh

### Issue: Rate limiting errors
**Solution**:
```python
# Edit config.py
DELAY_BETWEEN_SYMBOLS = 2  # Increase delay
FETCH_INTERVAL = 300  # Increase interval
```

### Issue: Streamlit Cloud app keeps restarting
**Solution**:
- Reduce number of symbols
- Increase FETCH_INTERVAL
- Check app logs for memory errors

---

## ✅ Test Checklist

Use this checklist to verify complete testing:

### Local Testing
- [ ] Dependencies install correctly
- [ ] Data collector runs without errors
- [ ] Database file is created
- [ ] Dashboard launches successfully
- [ ] Market overview displays
- [ ] Top gainers/losers tables work
- [ ] Stock selection dropdown works
- [ ] Price chart renders
- [ ] Volume chart renders
- [ ] Statistics display correctly
- [ ] Background fetch works
- [ ] Auto-refresh works
- [ ] Manual fetch button works
- [ ] Different time ranges work
- [ ] Database cleanup works
- [ ] Error handling works

### Cloud Testing
- [ ] GitHub repository created
- [ ] Code pushed successfully
- [ ] App deploys on Streamlit Cloud
- [ ] Dashboard loads in cloud
- [ ] Data collection works in cloud
- [ ] All features work in cloud
- [ ] Auto-fetch works in cloud
- [ ] Performance is acceptable
- [ ] No memory errors
- [ ] App remains stable

### Performance
- [ ] Loads with 10 symbols
- [ ] Loads with 30 symbols
- [ ] Loads with 100 symbols (optional)
- [ ] Charts render quickly
- [ ] UI remains responsive
- [ ] Memory usage stable

---

## 📊 Performance Benchmarks

Target performance metrics:

| Metric | Target | Acceptable |
|--------|--------|------------|
| Page load time | < 3 seconds | < 5 seconds |
| Chart render time | < 1 second | < 2 seconds |
| Data fetch (10 symbols) | 10-15 seconds | < 20 seconds |
| Data fetch (30 symbols) | 30-45 seconds | < 60 seconds |
| Memory usage | < 200 MB | < 500 MB |
| Database size (1 day) | < 10 MB | < 50 MB |

---

## 🎯 Test Results Template

Use this template to document your test results:

```
Test Date: __________
Tester: __________

Environment:
- [ ] Local (OS: __________)
- [ ] Streamlit Cloud

Configuration:
- Number of symbols: __________
- Fetch interval: __________
- Test duration: __________

Results:
- [ ] All tests passed
- [ ] Some tests failed (details below)
- [ ] Critical issues found (details below)

Performance:
- Page load time: __________
- Average fetch time: __________
- Memory usage: __________

Issues Found:
1. __________
2. __________
3. __________

Notes:
__________
```

---

**Happy Testing! 🧪📊**
