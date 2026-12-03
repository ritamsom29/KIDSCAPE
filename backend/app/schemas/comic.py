from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class ComicPageOut(BaseModel):
    id: int
    comic_id: int
    page_number: int
    image_url: str
    narration_text: str
    panel_caption: Optional[str] = None

    model_config = {"from_attributes": True}


class CharacterSummary(BaseModel):
    id: int
    slug: str
    name: str
    role_title: str
    description: str
    personality: str
    character_image: str
    comic_slugs: str
    badge_color: str

    model_config = {"from_attributes": True}


class ComicOut(BaseModel):
    id: int
    slug: str
    title: str
    subtitle: Optional[str] = None
    description: str
    cover_url: str
    pdf_url: str
    category: str
    age_group: str
    page_count: int
    reading_duration: str
    reading_minutes: int
    popularity_score: int
    is_trending: bool
    is_popular: bool
    accent_color: str
    created_at: datetime
    is_favourite: bool = False
    current_page: Optional[int] = None
    completed: bool = False

    model_config = {"from_attributes": True}


class ComicDetailOut(ComicOut):
    characters: List[CharacterSummary] = []
    related_comics: List[ComicOut] = []


class CategoryOut(BaseModel):
    id: Optional[int] = None
    name: str
    slug: str
    comic_count: int
    description: str
    color: str

    model_config = {"from_attributes": True}
