# AI News Dashboard - Setup Guide

## 🚀 Quick Start

### 1. Install Python

**Windows:**
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ✅ **IMPORTANT:** Check "Add Python to PATH" during installation
4. Verify installation:
   ```bash
   python --version
   ```

### 2. Install Dependencies

Open PowerShell in the project directory and run:

```bash
pip install -r requirements.txt
```

### 3. Set Up Supabase

#### A. Create Database Table

1. Go to your Supabase project dashboard
2. Click on **SQL Editor** in the left sidebar
3. Click **New Query**
4. Copy and paste the contents of `database_schema.sql`
5. Click **Run** to create the `articles` table

#### B. Get API Credentials

1. In your Supabase dashboard, go to **Settings** → **API**
2. Copy the following:
   - **Project URL** (looks like: `https://xxxxx.supabase.co`)
   - **anon/public key** (starts with `eyJ...`)

#### C. Create .env File

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your credentials:
   ```env
   SUPABASE_URL=https://your-project.supabase.co
   SUPABASE_KEY=your_anon_key_here
   ```

### 4. Test the Scrapers

#### Test Individual Scrapers

```bash
# Test Ben's Bites scraper
python tools/scrape_bens_bites.py

# Test The AI Rundown scraper
python tools/scrape_ai_rundown.py

# Test Supabase connection
python tools/supabase_client.py
```

#### Run Full Orchestrator

```bash
python tools/orchestrator.py
```

This will:
- Scrape both newsletters
- Save results to `.tmp/` directory
- Sync articles to Supabase
- Create a log file

### 5. View the Dashboard

1. Open `index.html` in your browser
2. Or use a local server (recommended):
   ```bash
   python -m http.server 8000
   ```
   Then visit: `http://localhost:8000`

---

## 📁 Project Structure

```
scraper/
├── tools/                      # Python scrapers
│   ├── scrape_bens_bites.py   # Ben's Bites scraper
│   ├── scrape_ai_rundown.py   # The AI Rundown scraper
│   ├── supabase_client.py     # Database client
│   └── orchestrator.py        # Runs all scrapers
├── DesignGuidelines/          # Brand assets
├── .tmp/                      # Temporary scrape data
├── index.html                 # Dashboard UI
├── styles.css                 # Styling
├── app.js                     # Frontend logic
├── database_schema.sql        # Supabase schema
├── requirements.txt           # Python dependencies
├── .env                       # API credentials (create this)
└── README.md                  # This file
```

---

## 🔄 Automation (24-Hour Refresh)

### Windows Task Scheduler

1. Create `run_scraper.bat`:
   ```batch
   @echo off
   cd /d %~dp0
   python tools/orchestrator.py
   ```

2. Open **Task Scheduler**
3. Create Basic Task:
   - **Name:** AI News Scraper
   - **Trigger:** Daily at 6:00 AM
   - **Action:** Start a program
   - **Program:** `C:\path\to\scraper\run_scraper.bat`

---

## 🐛 Troubleshooting

### Python not found
- Reinstall Python and check "Add to PATH"
- Or use full path: `C:\Python312\python.exe`

### Supabase connection error
- Verify `.env` credentials are correct
- Check Supabase project is active (not paused)
- Ensure `articles` table exists

### No articles scraped
- Check internet connection
- Websites may have changed structure (update scrapers)
- Check `.tmp/scrape_log.json` for errors

### Dashboard not loading articles
- Open browser console (F12) for errors
- Verify Supabase credentials in `app.js`
- Check CORS settings in Supabase (should allow your domain)

---

## 📝 Next Steps

1. ✅ Set up Supabase database
2. ✅ Configure `.env` file
3. ✅ Test scrapers
4. ✅ View dashboard
5. ⏰ Set up automation

---

## 🎨 Customization

### Add More Sources

1. Create new scraper in `tools/scrape_source_name.py`
2. Follow the pattern from existing scrapers
3. Add to `orchestrator.py`
4. Update dashboard filters

### Change Design

Edit `styles.css` to customize:
- Colors (currently: #BFF549 lime green accent)
- Fonts (currently: Inter)
- Layout and spacing

---

## 📧 Support

If you encounter issues:
1. Check the troubleshooting section
2. Review `.tmp/scrape_log.json` for errors
3. Check browser console for frontend errors
