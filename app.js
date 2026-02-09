// AI News Dashboard - Frontend Application
// Handles data fetching, filtering, and UI interactions

// Configuration - Replace with your Supabase credentials
const SUPABASE_URL = 'https://tedzkyjznxqmlzsjaxly.supabase.co';
const SUPABASE_ANON_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InRlZHpreWp6bnhxbWx6c2pheGx5Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzA2MDM2MjgsImV4cCI6MjA4NjE3OTYyOH0.RbcRifgscf-dwiEfevd5cJmxlRZlKqtu2pOZSEnk_DE';

// Global variables
let db = null;
let allArticles = [];
let currentFilter = 'all';
let savedArticleIds = new Set();
let elements = {};

// Fetch articles from Supabase
async function fetchArticles() {
    try {
        showLoading(true);

        const twentyFourHoursAgo = new Date();
        twentyFourHoursAgo.setHours(twentyFourHoursAgo.getHours() - 24);

        const { data, error } = await db
            .from('articles')
            .select('*')
            .gte('published_date', twentyFourHoursAgo.toISOString())
            .order('published_date', { ascending: false });

        if (error) throw error;

        allArticles = data || [];
        savedArticleIds = new Set(allArticles.filter(a => a.is_saved).map(a => a.id));

        updateStats();
        renderArticles();
        updateLastUpdatedTime();

        console.log('Loaded ' + allArticles.length + ' articles');

    } catch (error) {
        console.error('Error fetching articles:', error);
        showError('Failed to load articles. Please check your Supabase configuration.');
    } finally {
        showLoading(false);
    }
}

// Toggle save status
async function toggleSave(articleId) {
    try {
        const isSaved = savedArticleIds.has(articleId);
        const newStatus = !isSaved;

        if (newStatus) {
            savedArticleIds.add(articleId);
        } else {
            savedArticleIds.delete(articleId);
        }
        updateStats();
        renderArticles();

        const { error } = await db
            .from('articles')
            .update({ is_saved: newStatus })
            .eq('id', articleId);

        if (error) throw error;

    } catch (error) {
        console.error('Error toggling save:', error);
        if (savedArticleIds.has(articleId)) {
            savedArticleIds.delete(articleId);
        } else {
            savedArticleIds.add(articleId);
        }
        updateStats();
        renderArticles();
    }
}

// Run scraper function
async function runScraper() {
    const scraperBtn = elements.scraperBtn;

    try {
        scraperBtn.disabled = true;
        scraperBtn.classList.add('running');
        scraperBtn.innerHTML = `
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"/>
                <path d="M12 6v6l4 2"/>
            </svg>
            Running...
        `;

        console.log('Starting scraper...');

        const response = await fetch('http://localhost:5000/run-scraper', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (!response.ok) {
            throw new Error('Scraper API not running');
        }

        const result = await response.json();
        console.log('Scraper result:', result);

        scraperBtn.innerHTML = `
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"/>
                <path d="M9 12l2 2 4-4"/>
            </svg>
            Success!
        `;

        setTimeout(() => {
            fetchArticles();
            scraperBtn.innerHTML = `
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <circle cx="12" cy="12" r="10"/>
                    <path d="M9 12l2 2 4-4"/>
                </svg>
                Run Scraper
            `;
            scraperBtn.disabled = false;
            scraperBtn.classList.remove('running');
        }, 2000);

    } catch (error) {
        console.error('Error running scraper:', error);

        scraperBtn.innerHTML = `
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"/>
                <path d="M15 9l-6 6M9 9l6 6"/>
            </svg>
            Error
        `;

        setTimeout(() => {
            scraperBtn.innerHTML = `
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <circle cx="12" cy="12" r="10"/>
                    <path d="M9 12l2 2 4-4"/>
                </svg>
                Run Scraper
            `;
            scraperBtn.disabled = false;
            scraperBtn.classList.remove('running');
        }, 2000);

        alert('Could not run scraper. Make sure the Flask server is running:\n\npython api_server.py');
    }
}

// Render articles
function renderArticles() {
    const filteredArticles = getFilteredArticles();

    if (filteredArticles.length === 0) {
        showEmpty(true);
        return;
    }

    showEmpty(false);

    elements.articlesGrid.innerHTML = filteredArticles
        .map(article => createArticleCard(article))
        .join('');

    document.querySelectorAll('.save-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.stopPropagation();
            toggleSave(btn.dataset.articleId);
        });
    });

    document.querySelectorAll('.article-card').forEach(card => {
        card.addEventListener('click', () => {
            window.open(card.dataset.url, '_blank');
        });
    });
}

// Create article card HTML
function createArticleCard(article) {
    const isSaved = savedArticleIds.has(article.id);
    const sourceClass = 'source-' + article.source;
    const sourceName = formatSourceName(article.source);
    const formattedDate = formatDate(article.published_date);

    // Generate dynamic, colorful SVG based on article title
    function generateArticleImage(title, source) {
        let hash = 0;
        for (let i = 0; i < title.length; i++) {
            hash = title.charCodeAt(i) + ((hash << 5) - hash);
        }
        const hue1 = Math.abs(hash % 360);
        const hue2 = (hue1 + 60) % 360;
        const accentColor = source === 'bens_bites' ? '%23BFF549' : '%237FE5A8';

        return `data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='800' height='400'%3E%3Cdefs%3E%3ClinearGradient id='g${Math.abs(hash)}' x1='0%25' y1='0%25' x2='100%25' y2='100%25'%3E%3Cstop offset='0%25' style='stop-color:hsl(${hue1},70%25,20%25)'/%3E%3Cstop offset='100%25' style='stop-color:hsl(${hue2},70%25,15%25)'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='800' height='400' fill='url(%23g${Math.abs(hash)})'/%3E%3Ccircle cx='650' cy='100' r='120' fill='${accentColor}' opacity='0.1'/%3E%3Ccircle cx='150' cy='320' r='80' fill='${accentColor}' opacity='0.15'/%3E%3Ctext x='50%25' y='50%25' dominant-baseline='middle' text-anchor='middle' font-family='Inter,sans-serif' font-size='48' font-weight='700' fill='${accentColor}' opacity='0.9'%3EAI%3C/text%3E%3C/svg%3E`;
    }

    const imageUrl = article.image_url || generateArticleImage(article.title, article.source);

    return `
        <article class="article-card" data-url="${article.url}">
            <div class="article-image">
                <img src="${imageUrl}" alt="${escapeHtml(article.title)}" loading="lazy">
            </div>
            
            <div class="article-content">
                <div class="article-header">
                    <span class="article-source ${sourceClass}">${sourceName}</span>
                    <button class="save-btn ${isSaved ? 'saved' : ''}" 
                            data-article-id="${article.id}"
                            aria-label="${isSaved ? 'Unsave' : 'Save'} article">
                        ${isSaved ? '⭐' : '☆'}
                    </button>
                </div>
                
                <h2 class="article-title">${escapeHtml(article.title)}</h2>
                
                ${article.summary ? `
                    <p class="article-summary">${escapeHtml(article.summary)}</p>
                ` : ''}
                
                <div class="article-footer">
                    <span class="article-author">${escapeHtml(article.author || 'Unknown')}</span>
                    <span class="article-date">${formattedDate}</span>
                </div>
            </div>
        </article>
    `;
}

// Update stats
function updateStats() {
    const filteredArticles = getFilteredArticles();
    elements.totalCount.textContent = filteredArticles.length;
    elements.savedCount.textContent = savedArticleIds.size;
}

// Update timestamp
function updateLastUpdatedTime() {
    elements.lastUpdatedTime.textContent = new Date().toLocaleString();
}

// Get filtered articles
function getFilteredArticles() {
    if (currentFilter === 'all') {
        return allArticles;
    } else if (currentFilter === 'saved') {
        return allArticles.filter(a => savedArticleIds.has(a.id));
    } else {
        return allArticles.filter(a => a.source === currentFilter);
    }
}

// Set filter
function setFilter(filter) {
    currentFilter = filter;

    elements.filterBtns.forEach(btn => {
        if (btn.dataset.filter === filter) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });

    updateStats();
    renderArticles();
}

// UI state functions
function showLoading(show) {
    if (show) {
        elements.loadingState.classList.remove('hidden');
        elements.emptyState.classList.add('hidden');
        elements.articlesGrid.classList.add('hidden');
    } else {
        elements.loadingState.classList.add('hidden');
    }
}

function showEmpty(show) {
    if (show) {
        elements.emptyState.classList.remove('hidden');
        elements.articlesGrid.classList.add('hidden');
    } else {
        elements.emptyState.classList.add('hidden');
        elements.articlesGrid.classList.remove('hidden');
    }
}

function showError(message) {
    elements.emptyState.classList.remove('hidden');
    elements.emptyState.querySelector('h2').textContent = 'Error';
    elements.emptyState.querySelector('p').textContent = message;
    elements.articlesGrid.classList.add('hidden');
}

// Utility functions
function formatSourceName(source) {
    const names = {
        'bens_bites': "Ben's Bites",
        'ai_rundown': 'The AI Rundown',
        'reddit': 'Reddit'
    };
    return names[source] || source;
}

function formatDate(dateString) {
    const date = new Date(dateString);
    const now = new Date();
    const diffMs = now - date;
    const diffHours = Math.floor(diffMs / (1000 * 60 * 60));

    if (diffHours < 1) {
        const diffMins = Math.floor(diffMs / (1000 * 60));
        return diffMins + 'm ago';
    } else if (diffHours < 24) {
        return diffHours + 'h ago';
    } else {
        return date.toLocaleDateString();
    }
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function () {
    console.log('AI News Dashboard initialized');

    // Get DOM elements
    elements = {
        loadingState: document.getElementById('loading-state'),
        emptyState: document.getElementById('empty-state'),
        articlesGrid: document.getElementById('articles-grid'),
        totalCount: document.getElementById('total-count'),
        savedCount: document.getElementById('saved-count'),
        lastUpdatedTime: document.getElementById('last-updated-time'),
        refreshBtn: document.getElementById('refresh-btn'),
        scraperBtn: document.getElementById('scraper-btn'),
        filterBtns: document.querySelectorAll('.filter-btn')
    };

    // Initialize Supabase
    try {
        if (typeof window.supabase === 'undefined') {
            throw new Error('Supabase library not loaded');
        }
        db = window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);
        console.log('Supabase client initialized');
    } catch (error) {
        console.error('Failed to initialize Supabase:', error);
        showError('Failed to load Supabase. Please check your internet connection.');
        return;
    }

    // Check configuration
    if (SUPABASE_URL === 'YOUR_SUPABASE_URL_HERE' || SUPABASE_ANON_KEY === 'YOUR_SUPABASE_ANON_KEY_HERE') {
        showError('Please configure your Supabase credentials in app.js (lines 5-6)');
        return;
    }

    // Set up event listeners
    elements.filterBtns.forEach(function (btn) {
        btn.addEventListener('click', function () {
            setFilter(btn.dataset.filter);
        });
    });

    elements.refreshBtn.addEventListener('click', function () {
        fetchArticles();
    });

    elements.scraperBtn.addEventListener('click', function () {
        runScraper();
    });

    // Load data
    fetchArticles();

    // Auto-refresh every 5 minutes
    setInterval(function () {
        console.log('Auto-refreshing...');
        fetchArticles();
    }, 5 * 60 * 1000);
});
