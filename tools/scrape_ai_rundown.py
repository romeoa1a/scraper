"""
Scraper for The AI Rundown newsletter
Extracts latest AI news articles from therundown.ai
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

def scrape_ai_rundown() -> List[Dict]:
    """
    Scrape latest articles from The AI Rundown
    
    Returns:
        List of article dictionaries with keys: title, url, published_date, source, summary
    """
    url = "https://www.therundown.ai"
    articles = []
    
    try:
        print(f"[AI Rundown] Fetching {url}...")
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find article cards/links
        # Look for article containers - adjust selectors based on actual HTML structure
        article_containers = soup.find_all('article') or soup.find_all('div', class_=lambda x: x and 'article' in x.lower())
        
        if not article_containers:
            # Try finding links in main content
            article_containers = soup.find_all('a', href=True)
        
        print(f"[AI Rundown] Found {len(article_containers)} potential articles")
        
        # Calculate 24 hours ago
        cutoff_time = datetime.now() - timedelta(hours=24)
        
        seen_urls = set()  # Avoid duplicates
        
        for container in article_containers[:15]:  # Limit to first 15
            try:
                # Extract title
                title_elem = container.find('h1') or container.find('h2') or container.find('h3')
                
                # If container is a link itself, use its text
                if not title_elem and container.name == 'a':
                    title_elem = container
                
                if not title_elem:
                    continue
                
                title = title_elem.get_text(strip=True)
                
                # Skip if title is too short (likely not an article)
                if len(title) < 10:
                    continue
                
                # Extract URL
                if container.name == 'a':
                    article_url = container['href']
                else:
                    link_elem = container.find('a', href=True)
                    if not link_elem:
                        continue
                    article_url = link_elem['href']
                
                # Make URL absolute
                if not article_url.startswith('http'):
                    article_url = f"https://www.therundown.ai{article_url}"
                
                # Skip duplicates
                if article_url in seen_urls:
                    continue
                seen_urls.add(article_url)
                
                # Extract summary/description
                summary_elem = container.find('p') or container.find('div', class_=lambda x: x and 'description' in x.lower() if x else False)
                summary = summary_elem.get_text(strip=True) if summary_elem else ""
                
                # Extract image if available
                image_url = None
                img_elem = container.find('img', src=True)
                if img_elem:
                    image_url = img_elem['src']
                    # Make URL absolute if needed
                    if image_url and not image_url.startswith('http'):
                        image_url = f"https://www.therundown.ai{image_url}"
                
                # Extract date if available
                date_elem = container.find('time') or container.find('span', class_=lambda x: x and 'date' in x.lower() if x else False)
                
                if date_elem and date_elem.get('datetime'):
                    published_date = date_elem['datetime']
                else:
                    # Use current time as fallback
                    published_date = datetime.now().isoformat()
                
                article = {
                    'title': title,
                    'url': article_url,
                    'published_date': published_date,
                    'source': 'ai_rundown',
                    'summary': summary[:500] if summary else "",  # Limit summary length
                    'author': 'The Rundown AI Team',
                    'image_url': image_url
                }
                
                articles.append(article)
                print(f"[AI Rundown] ✓ {title[:60]}...")
                
            except Exception as e:
                print(f"[AI Rundown] Error parsing article: {e}")
                continue
        
        print(f"[AI Rundown] Successfully scraped {len(articles)} articles")
        
    except requests.exceptions.RequestException as e:
        print(f"[AI Rundown] Network error: {e}")
    except Exception as e:
        print(f"[AI Rundown] Unexpected error: {e}")
    
    return articles


def save_to_tmp(articles: List[Dict], filename: str = "ai_rundown.json"):
    """Save scraped articles to .tmp directory"""
    os.makedirs('.tmp', exist_ok=True)
    filepath = os.path.join('.tmp', filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)
    
    print(f"[AI Rundown] Saved {len(articles)} articles to {filepath}")


if __name__ == "__main__":
    print("=" * 60)
    print("The AI Rundown Scraper")
    print("=" * 60)
    
    articles = scrape_ai_rundown()
    
    if articles:
        save_to_tmp(articles)
        print(f"\n✅ Scraping complete! Found {len(articles)} articles")
    else:
        print("\n⚠️ No articles found")
