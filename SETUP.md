# 🎯 Quick Setup Instructions

## Step 1: Install Python

1. Download Python from: https://www.python.org/downloads/
2. ✅ **IMPORTANT:** Check "Add Python to PATH" during installation
3. Restart your terminal/PowerShell

## Step 2: Install Dependencies

Open PowerShell in this folder and run:

```powershell
pip install -r requirements.txt
```

## Step 3: Configure Supabase

### A. Run the Database Schema

1. Go to your Supabase project dashboard
2. Click **SQL Editor** (left sidebar)
3. Click **New Query**
4. Copy and paste the contents of `database_schema.sql`
5. Click **Run**

### B. Get Your Credentials

1. In Supabase dashboard, go to **Settings** → **API**
2. Copy:
   - **Project URL** (e.g., `https://xxxxx.supabase.co`)
   - **anon/public key** (starts with `eyJ...`)

### C. Update Configuration Files

#### For Python Scrapers:

1. Create `.env` file (copy from `.env.example`):
   ```powershell
   copy .env.example .env
   ```

2. Edit `.env` and add your credentials:
   ```env
   SUPABASE_URL=https://your-project.supabase.co
   SUPABASE_KEY=your_anon_key_here
   ```

#### For Dashboard:

1. Open `app.js` in a text editor
2. Find lines 10-11:
   ```javascript
   const SUPABASE_URL = 'YOUR_SUPABASE_URL_HERE';
   const SUPABASE_ANON_KEY = 'YOUR_SUPABASE_ANON_KEY_HERE';
   ```
3. Replace with your actual credentials:
   ```javascript
   const SUPABASE_URL = 'https://your-project.supabase.co';
   const SUPABASE_ANON_KEY = 'eyJ...your_key_here';
   ```

## Step 4: Test the Scrapers

Run the orchestrator to scrape articles:

```powershell
python tools\orchestrator.py
```

Or double-click `run_scraper.bat`

This will:
- ✅ Scrape Ben's Bites
- ✅ Scrape The AI Rundown
- ✅ Save to Supabase
- ✅ Create log in `.tmp/scrape_log.json`

## Step 5: View the Dashboard

### Option A: Simple (Double-click)
Just double-click `index.html` to open in your browser

### Option B: Local Server (Recommended)
```powershell
python -m http.server 8000
```
Then visit: http://localhost:8000

## 🎉 You're Done!

Your dashboard should now display articles. You can:
- ⭐ Click the star to save articles
- 🔄 Click refresh to update
- 🎯 Use filters to view specific sources

---

## 🔄 Set Up Daily Automation (Optional)

1. Double-click `run_scraper.bat` to test
2. Open **Task Scheduler** (Windows)
3. Create Basic Task:
   - Name: AI News Scraper
   - Trigger: Daily at 6:00 AM
   - Action: Start a program
   - Program: `C:\path\to\scraper\run_scraper.bat`

---

## ❓ Troubleshooting

**"Python not found"**
- Reinstall Python with "Add to PATH" checked

**"No articles showing"**
- Check browser console (F12) for errors
- Verify Supabase credentials in both `.env` and `app.js`
- Make sure you ran the scraper first

**"Supabase error"**
- Verify credentials are correct
- Check database table exists (run `database_schema.sql`)
- Ensure project is not paused in Supabase

---

## 📚 Full Documentation

See `README.md` for complete documentation.
