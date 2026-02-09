"""
Orchestrator - Runs all scrapers and syncs to Supabase
Coordinates the entire scraping pipeline
"""

import json
import os
import sys
from datetime import datetime
from typing import List, Dict
import time

# Fix encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Import scrapers
from scrape_bens_bites import scrape_bens_bites
from scrape_ai_rundown import scrape_ai_rundown
from supabase_client import SupabaseClient


def run_all_scrapers() -> List[Dict]:
    """
    Run all newsletter scrapers
    
    Returns:
        Combined list of all articles from all sources
    """
    all_articles = []
    
    print("\n" + "=" * 60)
    print("RUNNING ALL SCRAPERS")
    print("=" * 60 + "\n")
    
    # Scrape Ben's Bites
    print("Scraping Ben's Bites...")
    bens_bites_articles = scrape_bens_bites()
    all_articles.extend(bens_bites_articles)
    time.sleep(2)  # Polite delay between requests
    
    # Scrape The AI Rundown
    print("\nScraping The AI Rundown...")
    ai_rundown_articles = scrape_ai_rundown()
    all_articles.extend(ai_rundown_articles)
    
    print("\n" + "=" * 60)
    print(f"SCRAPING COMPLETE: {len(all_articles)} total articles")
    print("=" * 60)
    
    # Generate images for articles without them
    print("\nGenerating images for articles without images...")
    articles_needing_images = [a for a in all_articles if not a.get('image_url')]
    
    if articles_needing_images:
        import requests
        import os
        from dotenv import load_dotenv
        
        load_dotenv()
        api_key = os.getenv('NANA_BANANA_API_KEY')
        
        if not api_key or api_key == 'your_api_key_here':
            print("WARNING: NANA_BANANA_API_KEY not configured in .env file")
            print("Skipping image generation. Add your API key to .env to enable this feature.")
        else:
            for article in articles_needing_images:
                try:
                    # Use Nana Banana API to generate image
                    prompt = f"AI technology news thumbnail for article: {article['title'][:100]}, modern tech aesthetic, dark theme with bright accents, professional, 16:9"
                    response = requests.post(
                        'https://api.nana-banana.com/v1/images/generations',
                        headers={'Authorization': f'Bearer {api_key}'},
                        json={'prompt': prompt, 'size': '800x400'},
                        timeout=30
                    )
                    if response.status_code == 200:
                        article['image_url'] = response.json().get('url')
                        print(f"Generated image for: {article['title'][:50]}...")
                    else:
                        print(f"Image generation failed (status {response.status_code}): {response.text[:100]}")
                except Exception as e:
                    print(f"Failed to generate image: {e}")
                    continue
    
    return all_articles


def save_scrape_log(articles: List[Dict], success: bool):
    """Save scraping log to .tmp directory"""
    os.makedirs('.tmp', exist_ok=True)
    
    log = {
        'timestamp': datetime.now().isoformat(),
        'success': success,
        'total_articles': len(articles),
        'sources': {
            'bens_bites': len([a for a in articles if a['source'] == 'bens_bites']),
            'ai_rundown': len([a for a in articles if a['source'] == 'ai_rundown'])
        },
        'articles': articles
    }
    
    log_path = os.path.join('.tmp', 'scrape_log.json')
    with open(log_path, 'w', encoding='utf-8') as f:
        json.dump(log, f, indent=2, ensure_ascii=False)
    
    print(f"\nScrape log saved to {log_path}")


def main():
    """Main orchestration function"""
    start_time = time.time()
    
    print("\n" + "=" * 60)
    print("AI NEWS DASHBOARD - SCRAPER ORCHESTRATOR")
    print("=" * 60 + "\n")
    
    try:
        # Step 1: Run all scrapers
        articles = run_all_scrapers()
        
        if not articles:
            print("\nWARNING: No articles found from any source")
            save_scrape_log([], False)
            return
        
        # Step 2: Connect to Supabase and insert articles
        print("\nSyncing to Supabase...")
        db = SupabaseClient()
        inserted_count = db.insert_articles(articles)
        
        # Step 3: Save log
        save_scrape_log(articles, True)
        
        # Summary
        elapsed_time = time.time() - start_time
        print("\n" + "=" * 60)
        print("ORCHESTRATION COMPLETE")
        print("=" * 60)
        print(f"Total articles scraped: {len(articles)}")
        print(f"Articles synced to database: {inserted_count}")
        print(f"Time elapsed: {elapsed_time:.2f} seconds")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\nERROR: Orchestration failed: {e}")
        import traceback
        traceback.print_exc()
        save_scrape_log([], False)
        raise


if __name__ == "__main__":
    main()
