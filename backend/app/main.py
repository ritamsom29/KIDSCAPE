from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import get_settings
from app.database.base import Base
from app.database.session import SessionLocal, engine
import app.models  # noqa: F401 - register all SQLAlchemy models
from app.routers import auth, characters, comics, library, parent, storage
from app.services.seed_data import seed_database

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="KIDSCAPE Digital Comic Universe API with Supabase PostgreSQL & Cloudflare R2",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Local storage mount used when Cloudflare R2 is not configured
app.mount(
    "/storage/kidscape-library",
    StaticFiles(directory=str(settings.LOCAL_STORAGE_DIR)),
    name="kidscape-storage",
)

app.include_router(auth.router)
app.include_router(comics.router)
app.include_router(characters.router)
app.include_router(library.router)
app.include_router(parent.router)
app.include_router(storage.router)


@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "service": "KIDSCAPE API",
        "database": "postgresql" if settings.IS_POSTGRES else "sqlite",
        "storage": "r2" if settings.r2_configured else "local",
        "allow_demo_login": settings.ALLOW_DEMO_LOGIN,
    }
