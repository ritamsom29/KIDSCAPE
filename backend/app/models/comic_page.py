from sqlalchemy import Column, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database.base import Base


class ComicPage(Base):
    __tablename__ = "comic_pages"
    __table_args__ = (
        UniqueConstraint("comic_id", "page_number", name="uq_comic_page_number"),
    )

    id = Column(Integer, primary_key=True, index=True)
    comic_id = Column(
        Integer, ForeignKey("comics.id", ondelete="CASCADE"), nullable=False, index=True
    )
    page_number = Column(Integer, nullable=False)
    image_url = Column(String(500), nullable=False)
    narration_text = Column(Text, nullable=False, default="")
    panel_caption = Column(String(250), nullable=True)

    comic = relationship("Comic", back_populates="pages")
