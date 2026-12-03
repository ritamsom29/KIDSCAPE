from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database.base import Base


class Comic(Base):
    __tablename__ = "comics"

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String(120), unique=True, index=True, nullable=False)
    title = Column(String(200), nullable=False, index=True)
    subtitle = Column(String(250), nullable=True)
    description = Column(Text, nullable=False)
    cover_url = Column(String(500), nullable=False)
    pdf_url = Column(String(500), nullable=False)
    category = Column(String(80), nullable=False, index=True)
    age_group = Column(String(30), nullable=False, index=True)  # e.g. "5-8", "7-11", "8-13"
    page_count = Column(Integer, nullable=False, default=18)
    reading_duration = Column(String(40), nullable=False, default="10 mins")
    reading_minutes = Column(Integer, nullable=False, default=10)
    popularity_score = Column(Integer, nullable=False, default=100)
    is_trending = Column(Boolean, nullable=False, default=False)
    is_popular = Column(Boolean, nullable=False, default=True)
    accent_color = Column(String(30), nullable=False, default="#F27D42")
    created_at = Column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    pages = relationship(
        "ComicPage",
        back_populates="comic",
        order_by="ComicPage.page_number",
        cascade="all, delete-orphan",
    )
    progress_entries = relationship(
        "ReadingProgress", back_populates="comic", cascade="all, delete-orphan"
    )
    favourites = relationship(
        "Favourite", back_populates="comic", cascade="all, delete-orphan"
    )
    bookmarks = relationship(
        "Bookmark", back_populates="comic", cascade="all, delete-orphan"
    )
