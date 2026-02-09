"""
Scraper for Ben's Bites newsletter
Extracts latest AI news articles from bensbites.co
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import json
import os
from typing import List, Dict

# User-Agent to avoid being blocked
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def scrape_bens_bites() -> List[Dict]:
    """
    Scrape latest articles from Ben's Bites
    
    Returns:
        List of article dictionaries with keys: title, url, published_date, source, summary
    """
    url = "https://www.bensbites.co"
    articles = []
    
    try:
        print(f"[Ben's Bites] Fetching {url}...")
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find article links (Substack structure)
        # Look for post previews - these contain article information
        post_previews = soup.find_all('div', class_='post-preview')
        
        if not post_previews:
            # Alternative: look for links in the main content area
            post_previews = soup.find_all('a', class_='post-preview-title')
        
        print(f"[Ben's Bites] Found {len(post_previews)} potential articles")
        
        # Calculate 24 hours ago
        cutoff_time = datetime.now() - timedelta(hours=24)
        
        for preview in post_previews[:10]:  # Limit to first 10 articles
            try:
                # Extract title
                title_elem = preview.find('h3') or preview.find('h2') or preview.find('a')
                if not title_elem:
                    continue
                    
                title = title_elem.get_text(strip=True)
                
                # Extract URL
                link_elem = preview.find('a', href=True) or (preview if preview.name == 'a' else None)
                if not link_elem:
                    continue
                    
                article_url = link_elem['href']
                if not article_url.startswith('http'):
                    article_url = f"https://www.bensbites.co{article_url}"
                
                # Extract summary if available
                summary_elem = preview.find('div', class_='post-preview-description') or preview.find('p')
                summary = summary_elem.get_text(strip=True) if summary_elem else ""
                
                # Extract image if available
                image_url = None
                img_elem = preview.find('img', src=True)
                if img_elem:
                    image_url = img_elem['src']
                    # Make URL absolute if needed
                    if image_url and not image_url.startswith('http'):
                        image_url = f"https://www.bensbites.co{image_url}"
                
                # For Substack, we'll use current time as published date
                # (actual date would require visiting each article page)
                published_date = datetime.now().isoformat()
                
                article = {
                    'title': title,
                    'url': article_url,
                    'published_date': published_date,
                    'source': 'bens_bites',
                    'summary': summary[:500] if summary else "",  # Limit summary length
                    'author': 'Ben Tossell',
                    'image_url': image_url
                }
                
                articles.append(article)
                print(f"[Ben's Bites] ✓ {title[:60]}...")
                
            except Exception as e:
                print(f"[Ben's Bites] Error parsing article: {e}")
                continue
        
        print(f"[Ben's Bites] Successfully scraped {len(articles)} articles")
        
    except requests.exceptions.RequestException as e:
        print(f"[Ben's Bites] Network error: {e}")
    except Exception as e:
        print(f"[Ben's Bites] Unexpected error: {e}")
    
    return articles


def save_to_tmp(articles: List[Dict], filename: str = "bens_bites.json"):
    """Save scraped articles to .tmp directory"""
    os.makedirs('.tmp', exist_ok=True)
    filepath = os.path.join('.tmp', filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)
    
    print(f"[Ben's Bites] Saved {len(articles)} articles to {filepath}")


if __name__ == "__main__":
    print("=" * 60)
    print("Ben's Bites Scraper")
    print("=" * 60)
    
    articles = scrape_bens_bites()
    
    if articles:
        save_to_tmp(articles)
        print(f"\n✅ Scraping complete! Found {len(articles)} articles")
    else:
        print("\n⚠️ No articles found")
