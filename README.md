# KIDSCAPE — Interactive Digital Comic Book Universe

A full-stack digital comic-book platform for children aged 5–13 built with **React + Vite + Tailwind CSS + Framer Motion + StPageFlip** on the frontend and **Python FastAPI + SQLAlchemy + Supabase PostgreSQL + Cloudflare R2** on the backend.

## Features

- **3D Interactive Comic Reader (`StPageFlip`)**: Realistic double-page spread on desktop, single-page swipeable view on mobile, curved shadows, zoom controls, fullscreen mode, synthesized paper page-flip sound effects, lazy loading + nearby page preloading, page bookmarking, and automatic progress saving.
- **Audio Story Narration**: Built-in Web Speech Synthesis read-aloud bar with Play, Pause, Resume, Stop, and narration text display.
- **Comic Discovery & Library**: Live search, 8 genre filters, age-group filtering, sorting, Favourites, Bookmarks, Reading History, Continue Reading, and Achievement Badges.
- **Parent Dashboard**: Role-protected parent space (`role: "parent"`) displaying reading duration, completed comics, favourite categories, child daily goals, and privacy controls.
- **Dual-Format Comic Pipeline**: Individual `.webp` pages for ultra-fast reader rendering plus compiled multi-page `.pdf` downloads.

## Local Development

### 1. Backend (FastAPI)

```powershell
cd backend
python -m uvicorn app.main:app --reload --port 8000
```

- API Docs: `http://127.0.0.1:8000/docs`
- Without Supabase/R2 credentials in `backend/.env`, the backend automatically runs in local mode with SQLite (`backend/kidscape.db`) and local static WebP/PDF storage (`backend/storage/kidscape-library/`).

### 2. Frontend (React + Vite)

```powershell
cd frontend
npm install
npm run dev
```

- Open `http://localhost:5173`

## Adding Your Own Comic Illustrations

1. Place your cover and page WebP files inside:
   - `backend/storage/kidscape-library/comics/<slug>/cover.webp`
   - `backend/storage/kidscape-library/comics/<slug>/pages/page-01.webp` ... `page-20.webp`
2. Rebuild the downloadable PDFs:
   ```powershell
   python backend/scripts/prepare_comic_assets.py
   ```
3. (Optional) Upload all assets to Cloudflare R2:
   ```powershell
   python backend/scripts/upload_to_r2.py
   ```

## Connecting Supabase PostgreSQL & Cloudflare R2

Copy `backend/.env.example` to `backend/.env` and configure:
- `DATABASE_URL`: Your Supabase PostgreSQL connection string (`postgresql+psycopg2://...`). You can also run `backend/supabase_schema.sql` in the Supabase SQL Editor.
- `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET_NAME`, `R2_PUBLIC_URL`: Your Cloudflare R2 S3-compatible credentials.
- Set `VITE_API_BASE_URL` in `frontend/.env` when deploying frontend to Vercel and backend to Render.
