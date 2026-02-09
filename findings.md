# 🔍 Findings & Research Log

**Created:** 2026-02-08T22:15:19-05:00

---

## Purpose
This document tracks all research, discoveries, constraints, and learnings throughout the project lifecycle.

---

## 📰 Source Research

### Ben's Bites
- **Status:** ✅ Research complete
- **Type:** Newsletter (Beehiiv platform, now on Substack)
- **Access Method:** Web scraping (RSS feeds not publicly accessible)
- **URL:** https://www.bensbites.co
- **Notes:** 
  - Originally on Beehiiv, now migrated to Substack
  - RSS feed URLs (bensbites.beehiiv.com/feed) return 404
  - Will scrape latest articles from Substack homepage
  - Need to parse HTML to extract article titles, URLs, dates

### The AI Rundown
- **Status:** ✅ Research complete
- **Type:** Newsletter (Beehiiv platform)
- **Access Method:** Web scraping (RSS feeds not publicly accessible)
- **URL:** https://www.therundown.ai
- **Notes:** 
  - Hosted on custom domain with Beehiiv backend
  - RSS feed URLs return 404
  - Homepage shows "Latest Articles" section with recent posts
  - Will scrape article cards from homepage

### Reddit
- **Status:** ✅ Research complete
- **Subreddits:** r/artificial, r/MachineLearning, r/OpenAI (to be confirmed with user)
- **Access Method:** PRAW (Python Reddit API Wrapper)
- **Notes:** 
  - Requires Reddit API credentials (client_id, client_secret, user_agent)
  - PRAW library provides clean interface to Reddit API
  - Can filter posts by "hot", "new", "top" within 24-hour timeframe
  - Rate limits: ~60 requests per minute 

---

## 🔧 Technical Discoveries

### Scraping Constraints
- **No Public RSS Feeds:** Both Ben's Bites and The Rundown AI don't provide public RSS feeds
- **Dynamic Content:** May need to handle JavaScript-rendered content (use requests + BeautifulSoup first, Selenium if needed)
- **Rate Limiting:** Implement delays between requests to avoid being blocked
- **User-Agent Headers:** Must set proper User-Agent to avoid 403 errors

### API Rate Limits
- **Reddit API (PRAW):** ~60 requests per minute
- **Supabase:** Free tier allows 500MB database, 2GB bandwidth/month
- **Web Scraping:** No official limits, but should implement 1-2 second delays

### Database Considerations
- **Deduplication:** Use article URL as unique constraint
- **Indexing:** Index on `published_date` and `is_saved` for fast queries
- **Timestamps:** Store all dates in UTC (timestamptz)

---

## 🎨 Design Inspirations

### Brand Guidelines (from user)
- **Primary/Accent Color:** #BFF549 (bright lime green)
- **Background:** #000000 (pure black)
- **Text Primary:** #000000 (black on light backgrounds)
- **Link Color:** #99A1AF (muted blue-gray)
- **Font:** Inter (all typography)
- **Typography Scale:**
  - H1: 96px
  - H2: 48px
  - Body: 24px

### Design Reference (deisgninspo.png)
- **Style:** Dark theme with purple/violet accents
- **Layout:** Card-based with smooth curves
- **Effects:** Glassmorphism, subtle gradients
- **Charts:** Smooth line charts with glow effects
- **Buttons:** Rounded, gradient-filled CTAs
- **Sidebar:** Dark with clear hierarchy
- **Data Display:** Large numbers with context labels

### Design Adaptation Strategy
- Combine user's lime green (#BFF549) with dark theme from inspiration
- Use glassmorphism for article cards
- Implement smooth hover animations
- Add subtle glow effects on interactive elements
- Use Inter font throughout for consistency

---

## ⚠️ Known Issues & Workarounds
- None yet
