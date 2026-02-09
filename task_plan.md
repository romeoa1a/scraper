# 📋 Task Plan: AI News Dashboard

**Created:** 2026-02-08T22:15:19-05:00

---

## 🎯 Project Goal

Build a beautiful, interactive dashboard that:
1. Scrapes AI news from Ben's Bites, The AI Rundown, and Reddit
2. Displays articles from the last 24 hours
3. Allows users to save favorite articles
4. Persists data in Supabase
5. Auto-refreshes every 24 hours

---

## 📊 Phases & Checklists

### ✅ Phase 0: Initialization (COMPLETE)
- [x] Create `gemini.md` (Project Constitution)
- [x] Create `task_plan.md` (This file)
- [x] Create `findings.md` (Research & discoveries)
- [x] Create `progress.md` (Execution log)
- [x] Receive brand guidelines and design inspiration
- [x] Research scraping methods
- [x] Create implementation plan
- [ ] Get user approval on Blueprint

---

### Phase 1: B - Blueprint (Vision & Logic)
- [ ] Answer 5 Discovery Questions
- [ ] Research scraping methods for each source
- [ ] Define exact data schema in `gemini.md`
- [ ] Document behavioral rules
- [ ] Get user approval on Blueprint

---

### Phase 2: L - Link (Connectivity)
- [ ] Set up Supabase project
- [ ] Create `.env` file with credentials
- [ ] Test Supabase connection
- [ ] Verify Ben's Bites accessibility
- [ ] Verify The AI Rundown accessibility
- [ ] Verify Reddit API/scraping access
- [ ] Build minimal "handshake" scripts

---

### Phase 3: A - Architect (3-Layer Build)

#### Layer 1: Architecture (SOPs)
- [ ] Create `architecture/scraper_sop.md`
- [ ] Create `architecture/database_sop.md`
- [ ] Create `architecture/dashboard_sop.md`

#### Layer 3: Tools (Python Scripts)
- [ ] Build `tools/scrape_bens_bites.py`
- [ ] Build `tools/scrape_ai_rundown.py`
- [ ] Build `tools/scrape_reddit.py`
- [ ] Build `tools/supabase_client.py`
- [ ] Build `tools/orchestrator.py` (runs all scrapers)

#### Dashboard
- [ ] Build `index.html` (structure)
- [ ] Build `styles.css` (gorgeous design)
- [ ] Build `app.js` (interactivity, Supabase integration)

---

### Phase 4: S - Stylize (Refinement & UI)
- [ ] Apply modern CSS (gradients, animations, glassmorphism)
- [ ] Add hover effects and micro-animations
- [ ] Implement responsive design
- [ ] Test UX flow (save/unsave, refresh persistence)
- [ ] Get user feedback on design

---

### Phase 5: T - Trigger (Deployment)
- [ ] Set up 24-hour cron job/scheduled task
- [ ] Test automation trigger
- [ ] Deploy dashboard (local or cloud)
- [ ] Final documentation update
- [ ] Project handoff

---

## 🚦 Current Status

**Phase:** 0 - Initialization  
**Next Action:** Complete Discovery Questions and research scraping methods  
**Blockers:** None
