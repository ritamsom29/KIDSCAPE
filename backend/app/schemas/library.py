from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field

from app.schemas.comic import ComicOut


class ProgressUpdateIn(BaseModel):
    comic_id: int
    current_page: int = Field(ge=1)
    completed: Optional[bool] = None
    minutes_read: Optional[int] = Field(default=None, ge=0)


class ProgressOut(BaseModel):
    id: int
    comic_id: int
    current_page: int
    completed: bool
    minutes_read: int
    updated_at: datetime
    comic: Optional[ComicOut] = None

    model_config = {"from_attributes": True}


class FavouriteToggleIn(BaseModel):
    comic_id: int


class FavouriteOut(BaseModel):
    id: int
    comic_id: int
    created_at: datetime
    comic: Optional[ComicOut] = None

    model_config = {"from_attributes": True}


class BookmarkCreateIn(BaseModel):
    comic_id: int
    page_number: int = Field(ge=1)
    note: Optional[str] = Field(default=None, max_length=200)


class BookmarkOut(BaseModel):
    id: int
    comic_id: int
    page_number: int
    note: Optional[str] = None
    created_at: datetime
    comic: Optional[ComicOut] = None

    model_config = {"from_attributes": True}


class AchievementOut(BaseModel):
    id: int
    achievement_code: str
    achievement_name: str
    description: str
    badge_icon: str
    earned_at: datetime

    model_config = {"from_attributes": True}


class LibrarySummaryOut(BaseModel):
    currently_reading: List[ProgressOut]
    completed_comics: List[ProgressOut]
    favourites: List[ComicOut]
    bookmarks: List[BookmarkOut]
    achievements: List[AchievementOut]
    history: List[ProgressOut]


class ParentSettingsIn(BaseModel):
    child_name: Optional[str] = Field(default=None, min_length=1, max_length=120)
    daily_goal_minutes: Optional[int] = Field(default=None, ge=5, le=180)
    narration_enabled: Optional[bool] = None
    safe_mode_only: Optional[bool] = None
