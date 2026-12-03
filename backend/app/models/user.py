from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from app.database.base import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(120), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="child")  # "child" | "parent"
    child_name = Column(String(120), nullable=True, default="Young Reader")
    daily_goal_minutes = Column(Integer, nullable=False, default=20)
    narration_enabled = Column(Boolean, nullable=False, default=True)
    safe_mode_only = Column(Boolean, nullable=False, default=True)
    created_at = Column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    progress_entries = relationship(
        "ReadingProgress", back_populates="user", cascade="all, delete-orphan"
    )
    favourites = relationship(
        "Favourite", back_populates="user", cascade="all, delete-orphan"
    )
    bookmarks = relationship(
        "Bookmark", back_populates="user", cascade="all, delete-orphan"
    )
    achievements = relationship(
        "Achievement", back_populates="user", cascade="all, delete-orphan"
    )
