# 🧬 Project Constitution: AI News Dashboard

**Last Updated:** 2026-02-08T22:15:19-05:00

---

## 📋 Project Overview

**Mission:** Build a beautiful, interactive dashboard that aggregates AI news from multiple sources (Ben's Bites, The AI Rundown, Reddit), displays articles from the last 24 hours, and allows users to save favorites with persistent storage.

---

## 🗂️ Data Schema

### Input Schema (Raw Scraped Data)

```json
{
  "source": "string (bens_bites | ai_rundown | reddit)",
  "scraped_at": "ISO8601 timestamp",
  "articles": [
    {
      "title": "string",
      "url": "string",
      "published_date": "ISO8601 timestamp",
      "summary": "string (optional)",
      "author": "string (optional)",
      "tags": ["string"] (optional)
    }
  ]
}
```

### Output Schema (Dashboard Payload)

```json
{
  "articles": [
    {
      "id": "uuid",
      "source": "string",
      "title": "string",
      "url": "string",
      "published_date": "ISO8601 timestamp",
      "summary": "string",
      "author": "string",
      "tags": ["string"],
      "is_saved": "boolean",
      "created_at": "ISO8601 timestamp"
    }
  ],
  "last_updated": "ISO8601 timestamp",
  "total_count": "integer",
  "saved_count": "integer"
}
```

### Supabase Schema (Database)

**Table: `articles`**
- `id` (uuid, primary key)
- `source` (text)
- `title` (text)
- `url` (text, unique)
- `published_date` (timestamptz)
- `summary` (text, nullable)
- `author` (text, nullable)
- `tags` (text[], nullable)
- `is_saved` (boolean, default false)
- `created_at` (timestamptz, default now())

---

## 🎯 Behavioral Rules

1. **24-Hour Window:** Only display articles published within the last 24 hours
2. **Deduplication:** Use article URL as unique identifier to prevent duplicates
3. **Persistence:** Saved articles remain visible even after refresh
4. **Auto-Refresh:** System checks for new articles every 24 hours
5. **Graceful Degradation:** If a source fails, display available data from other sources
6. **Visual Excellence:** Dashboard must be gorgeous, interactive, and modern

---

## 🏗️ Architectural Invariants

1. **Layer Separation:**
   - Architecture (SOPs) defines the "what" and "why"
   - Tools (Python scripts) execute the "how"
   - Navigation (LLM) orchestrates the flow

2. **Data Flow:**
   - Scrapers → `.tmp/` (raw JSON) → Supabase (persistent) → Dashboard (display)

3. **Error Handling:**
   - All scrapers must handle rate limits, timeouts, and missing data
   - Failed scrapes are logged but don't block other sources

4. **Testing Protocol:**
   - Test each scraper independently before integration
   - Verify Supabase connection before deploying dashboard

---

## 🔐 Integrations & Dependencies

### External Services
- **Supabase:** Database and authentication (credentials in `.env`)
- **Ben's Bites:** Newsletter scraping (method TBD)
- **The AI Rundown:** Newsletter scraping (method TBD)
- **Reddit:** API or scraping (method TBD)

### Tech Stack
- **Backend:** Python 3.x (scrapers, data processing)
- **Database:** Supabase (PostgreSQL)
- **Frontend:** HTML/CSS/JavaScript (vanilla, modern design)
- **Automation:** Cron job or scheduled task (24-hour interval)

---

## 📝 Maintenance Log

### 2026-02-08T22:15:19-05:00
- Project initialized
- Data schema defined
- Awaiting Discovery Questions completion
