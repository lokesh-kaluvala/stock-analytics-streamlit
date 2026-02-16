# 🚀 Quick Start Guide

Get the Stock Analytics Dashboard running in under 5 minutes!

## Option 1: Automated Setup (Easiest)

### Mac/Linux:
```bash
chmod +x setup.sh
./setup.sh
```

### Windows:
```cmd
setup.bat
```

Then open your browser to http://localhost:8501

---

## Option 2: Manual Setup (3 Commands)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Collect some data (run for 2-3 minutes, then Ctrl+C)
python collect_data.py

# 3. Start dashboard
streamlit run app.py
```

That's it! Dashboard opens at http://localhost:8501

---

## Option 3: Just the Dashboard (No prep needed)

```bash
# 1. Install
pip install -r requirements.txt

# 2. Start dashboard
streamlit run app.py

# 3. In the dashboard sidebar, click "🔄 Fetch Now"
```

---

## 🎯 What to Try First

Once the dashboard is running:

1. **View Market Overview** - See top gainers and losers
2. **Click "🚀 Start Auto-Fetch"** - Enable automatic data collection
3. **Select a Stock** - Choose from dropdown for detailed analysis
4. **Enable Auto-Refresh** - Watch live updates
5. **Change Time Range** - See different historical periods

---

## 🌐 Deploy to Streamlit Cloud

```bash
# 1. Push to GitHub
git init
git add .
git commit -m "Stock analytics dashboard"
git push

# 2. Go to share.streamlit.io
# 3. Click "New app" → Select your repo → Deploy

# 4. Once deployed, click "Start Auto-Fetch" in the dashboard
```

---

## ⚡ Common Quick Fixes

**No data showing?**
→ Click "🔄 Fetch Now" button

**Want faster updates?**
→ Edit `config.py`: set `FETCH_INTERVAL = 60`

**Too many symbols?**
→ Edit `config.py`: reduce `SYMBOLS` list

**Database errors?**
→ Delete `stock_data.db` and restart

---

## 📚 More Information

- **Full documentation**: See `README.md`
- **Testing guide**: See `TESTING.md`
- **Configuration**: Edit `config.py`

---

**Questions? Issues?**

Check the Troubleshooting section in `README.md`

**Enjoy your dashboard! 📈💹**
