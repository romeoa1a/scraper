"""
Supabase Database Client
Handles all database operations for the AI News Dashboard
"""

import os
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class SupabaseClient:
    def __init__(self):
        """Initialize Supabase client with credentials from .env"""
        self.url = os.getenv('SUPABASE_URL')
        self.key = os.getenv('SUPABASE_KEY')
        
        if not self.url or not self.key:
            raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in .env file")
        
        self.client: Client = create_client(self.url, self.key)
        print("[Supabase] ✓ Connected successfully")
    
    def insert_articles(self, articles: List[Dict]) -> int:
        """
        Insert or update articles in the database
        Uses upsert to avoid duplicates based on URL
        
        Args:
            articles: List of article dictionaries
            
        Returns:
            Number of articles inserted/updated
        """
        if not articles:
            print("[Supabase] No articles to insert")
            return 0
        
        try:
            # Prepare articles for insertion
            prepared_articles = []
            for article in articles:
                prepared_articles.append({
                    'source': article.get('source', ''),
                    'title': article.get('title', ''),
                    'url': article.get('url', ''),
                    'published_date': article.get('published_date', datetime.now().isoformat()),
                    'summary': article.get('summary', ''),
                    'author': article.get('author', ''),
                    'is_saved': False
                })
            
            # Upsert articles (insert or update if URL already exists)
            response = self.client.table('articles').upsert(
                prepared_articles,
                on_conflict='url'  # Use URL as unique constraint
            ).execute()
            
            count = len(response.data) if response.data else 0
            print(f"[Supabase] ✓ Inserted/updated {count} articles")
            return count
            
        except Exception as e:
            print(f"[Supabase] Error inserting articles: {e}")
            return 0
    
    def get_recent_articles(self, hours: int = 24) -> List[Dict]:
        """
        Get articles published within the last N hours
        
        Args:
            hours: Number of hours to look back (default: 24)
            
        Returns:
            List of article dictionaries
        """
        try:
            cutoff_time = (datetime.now() - timedelta(hours=hours)).isoformat()
            
            response = self.client.table('articles')\
                .select('*')\
                .gte('published_date', cutoff_time)\
                .order('published_date', desc=True)\
                .execute()
            
            articles = response.data if response.data else []
            print(f"[Supabase] ✓ Retrieved {len(articles)} articles from last {hours} hours")
            return articles
            
        except Exception as e:
            print(f"[Supabase] Error fetching recent articles: {e}")
            return []
    
    def get_saved_articles(self) -> List[Dict]:
        """
        Get all saved articles
        
        Returns:
            List of saved article dictionaries
        """
        try:
            response = self.client.table('articles')\
                .select('*')\
                .eq('is_saved', True)\
                .order('created_at', desc=True)\
                .execute()
            
            articles = response.data if response.data else []
            print(f"[Supabase] ✓ Retrieved {len(articles)} saved articles")
            return articles
            
        except Exception as e:
            print(f"[Supabase] Error fetching saved articles: {e}")
            return []
    
    def toggle_save(self, article_id: str) -> bool:
        """
        Toggle the is_saved status of an article
        
        Args:
            article_id: UUID of the article
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # First, get current status
            response = self.client.table('articles')\
                .select('is_saved')\
                .eq('id', article_id)\
                .execute()
            
            if not response.data:
                print(f"[Supabase] Article {article_id} not found")
                return False
            
            current_status = response.data[0]['is_saved']
            new_status = not current_status
            
            # Update status
            self.client.table('articles')\
                .update({'is_saved': new_status})\
                .eq('id', article_id)\
                .execute()
            
            print(f"[Supabase] ✓ Article {article_id} saved status: {new_status}")
            return True
            
        except Exception as e:
            print(f"[Supabase] Error toggling save status: {e}")
            return False
    
    def get_all_articles(self) -> List[Dict]:
        """
        Get all articles (for testing/debugging)
        
        Returns:
            List of all article dictionaries
        """
        try:
            response = self.client.table('articles')\
                .select('*')\
                .order('created_at', desc=True)\
                .execute()
            
            articles = response.data if response.data else []
            print(f"[Supabase] ✓ Retrieved {len(articles)} total articles")
            return articles
            
        except Exception as e:
            print(f"[Supabase] Error fetching all articles: {e}")
            return []


def test_connection():
    """Test Supabase connection and basic operations"""
    try:
        client = SupabaseClient()
        
        # Test fetching articles
        print("\nTesting fetch recent articles...")
        articles = client.get_recent_articles(hours=24)
        print(f"Found {len(articles)} articles from last 24 hours")
        
        print("\n✅ Supabase connection test successful!")
        return True
        
    except Exception as e:
        print(f"\n❌ Supabase connection test failed: {e}")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("Supabase Client Test")
    print("=" * 60)
    test_connection()
