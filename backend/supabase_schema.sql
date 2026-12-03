-- =====================================================================
-- KIDSCAPE - Supabase PostgreSQL Schema & Row-Level Security Policies
-- Run this script in Supabase SQL Editor if provisioning manually.
-- SQLAlchemy Base.metadata.create_all() also initializes these tables.
-- =====================================================================

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'child' CHECK (role IN ('child', 'parent', 'admin')),
    child_name VARCHAR(120) DEFAULT 'Young Reader',
    daily_goal_minutes INTEGER NOT NULL DEFAULT 20,
    narration_enabled BOOLEAN NOT NULL DEFAULT TRUE,
    safe_mode_only BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS categories (
    id SERIAL PRIMARY KEY,
    name VARCHAR(80) UNIQUE NOT NULL,
    slug VARCHAR(100) UNIQUE NOT NULL,
    description VARCHAR(300) NOT NULL DEFAULT '',
    color VARCHAR(30) NOT NULL DEFAULT '#ECE6F9',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS comics (
    id SERIAL PRIMARY KEY,
    slug VARCHAR(120) UNIQUE NOT NULL,
    title VARCHAR(200) NOT NULL,
    subtitle VARCHAR(250),
    description TEXT NOT NULL,
    cover_url VARCHAR(500) NOT NULL,
    pdf_url VARCHAR(500) NOT NULL,
    category VARCHAR(80) NOT NULL,
    age_group VARCHAR(30) NOT NULL,
    page_count INTEGER NOT NULL DEFAULT 18,
    reading_duration VARCHAR(40) NOT NULL DEFAULT '10 mins',
    reading_minutes INTEGER NOT NULL DEFAULT 10,
    popularity_score INTEGER NOT NULL DEFAULT 100,
    is_trending BOOLEAN NOT NULL DEFAULT FALSE,
    is_popular BOOLEAN NOT NULL DEFAULT TRUE,
    accent_color VARCHAR(30) NOT NULL DEFAULT '#F27D42',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS comic_pages (
    id SERIAL PRIMARY KEY,
    comic_id INTEGER NOT NULL REFERENCES comics(id) ON DELETE CASCADE,
    page_number INTEGER NOT NULL,
    image_url VARCHAR(500) NOT NULL,
    narration_text TEXT NOT NULL DEFAULT '',
    panel_caption VARCHAR(250),
    CONSTRAINT uq_comic_page_number UNIQUE (comic_id, page_number)
);

CREATE TABLE IF NOT EXISTS characters (
    id SERIAL PRIMARY KEY,
    slug VARCHAR(100) UNIQUE NOT NULL,
    name VARCHAR(120) NOT NULL,
    role_title VARCHAR(120) NOT NULL,
    description TEXT NOT NULL,
    personality VARCHAR(255) NOT NULL,
    character_image VARCHAR(500) NOT NULL,
    comic_slugs VARCHAR(500) NOT NULL DEFAULT '',
    badge_color VARCHAR(40) NOT NULL DEFAULT '#ECE6F9'
);

CREATE TABLE IF NOT EXISTS reading_progress (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    comic_id INTEGER NOT NULL REFERENCES comics(id) ON DELETE CASCADE,
    current_page INTEGER NOT NULL DEFAULT 1,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    minutes_read INTEGER NOT NULL DEFAULT 1,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_progress_user_comic UNIQUE (user_id, comic_id)
);

CREATE TABLE IF NOT EXISTS favourites (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    comic_id INTEGER NOT NULL REFERENCES comics(id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_favourite_user_comic UNIQUE (user_id, comic_id)
);

CREATE TABLE IF NOT EXISTS bookmarks (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    comic_id INTEGER NOT NULL REFERENCES comics(id) ON DELETE CASCADE,
    page_number INTEGER NOT NULL,
    note VARCHAR(200),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_bookmark_user_comic_page UNIQUE (user_id, comic_id, page_number)
);

CREATE TABLE IF NOT EXISTS achievements (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    achievement_code VARCHAR(80) NOT NULL,
    achievement_name VARCHAR(120) NOT NULL,
    description VARCHAR(255) NOT NULL DEFAULT '',
    badge_icon VARCHAR(60) NOT NULL DEFAULT 'Award',
    earned_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_user_achievement UNIQUE (user_id, achievement_code)
);

-- Indexes for fast catalog & library queries
CREATE INDEX IF NOT EXISTS idx_comics_category ON comics(category);
CREATE INDEX IF NOT EXISTS idx_comics_age_group ON comics(age_group);
CREATE INDEX IF NOT EXISTS idx_comic_pages_comic_id ON comic_pages(comic_id);
CREATE INDEX IF NOT EXISTS idx_progress_user ON reading_progress(user_id);
CREATE INDEX IF NOT EXISTS idx_favourites_user ON favourites(user_id);
CREATE INDEX IF NOT EXISTS idx_bookmarks_user ON bookmarks(user_id);
CREATE INDEX IF NOT EXISTS idx_achievements_user ON achievements(user_id);

-- Public read access policies when using Supabase directly; backend service role bypasses RLS.
ALTER TABLE comics ENABLE ROW LEVEL SECURITY;
ALTER TABLE comic_pages ENABLE ROW LEVEL SECURITY;
ALTER TABLE characters ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "Public comics read" ON comics;
CREATE POLICY "Public comics read" ON comics FOR SELECT USING (true);

DROP POLICY IF EXISTS "Public pages read" ON comic_pages;
CREATE POLICY "Public pages read" ON comic_pages FOR SELECT USING (true);

DROP POLICY IF EXISTS "Public characters read" ON characters;
CREATE POLICY "Public characters read" ON characters FOR SELECT USING (true);
