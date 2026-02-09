-- AI News Dashboard - Database Schema
-- Create articles table with proper constraints and indexes

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create articles table
CREATE TABLE IF NOT EXISTS articles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source TEXT NOT NULL,
    title TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE,  -- URL is unique constraint for deduplication
    published_date TIMESTAMPTZ NOT NULL,
    summary TEXT,
    author TEXT,
    is_saved BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Create indexes for fast queries
CREATE INDEX IF NOT EXISTS idx_articles_published_date ON articles(published_date DESC);
CREATE INDEX IF NOT EXISTS idx_articles_is_saved ON articles(is_saved) WHERE is_saved = TRUE;
CREATE INDEX IF NOT EXISTS idx_articles_source ON articles(source);
CREATE INDEX IF NOT EXISTS idx_articles_created_at ON articles(created_at DESC);

-- Add comment to table
COMMENT ON TABLE articles IS 'Stores AI news articles from multiple sources (Ben''s Bites, The AI Rundown, Reddit)';

-- Add comments to columns
COMMENT ON COLUMN articles.source IS 'Source of the article: bens_bites, ai_rundown, or reddit';
COMMENT ON COLUMN articles.url IS 'Unique URL of the article (used for deduplication)';
COMMENT ON COLUMN articles.published_date IS 'When the article was published';
COMMENT ON COLUMN articles.is_saved IS 'Whether the user has saved this article';
COMMENT ON COLUMN articles.created_at IS 'When the article was first scraped and added to database';
