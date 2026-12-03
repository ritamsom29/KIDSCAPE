from sqlalchemy import Column, Integer, String, Text

from app.database.base import Base


class Character(Base):
    __tablename__ = "characters"

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String(100), unique=True, index=True, nullable=False)
    name = Column(String(120), nullable=False)
    role_title = Column(String(120), nullable=False)
    description = Column(Text, nullable=False)
    personality = Column(String(255), nullable=False)
    character_image = Column(String(500), nullable=False)
    comic_slugs = Column(String(500), nullable=False, default="")
    badge_color = Column(String(40), nullable=False, default="#ECE6F9")
