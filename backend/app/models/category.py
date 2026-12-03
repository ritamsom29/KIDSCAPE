from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Integer, String

from app.database.base import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(80), unique=True, nullable=False, index=True)
    slug = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(String(300), nullable=False, default="")
    color = Column(String(30), nullable=False, default="#ECE6F9")
    created_at = Column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )
