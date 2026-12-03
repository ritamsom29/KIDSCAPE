from typing import List
from sqlalchemy.orm import Session

from app.models.achievement import Achievement
from app.models.bookmark import Bookmark
from app.models.comic import Comic
from app.models.favourite import Favourite
from app.models.progress import ReadingProgress


ACHIEVEMENT_CATALOG = [
    {
        "code": "first_story",
        "name": "First Story",
        "description": "Completed your very first comic adventure!",
        "icon": "Sparkles",
    },
    {
        "code": "adventure_explorer",
        "name": "Adventure Explorer",
        "description": "Explored three or more comic worlds!",
        "icon": "Compass",
    },
    {
        "code": "story_collector",
        "name": "Story Collector",
        "description": "Completed all five magical KIDSCAPE stories!",
        "icon": "BookOpenCheck",
    },
    {
        "code": "super_reader",
        "name": "Super Reader",
        "description": "Read over 30 minutes across your library!",
        "icon": "Trophy",
    },
    {
        "code": "bookmark_buddy",
        "name": "Bookmark Buddy",
        "description": "Saved a favourite moment with a page bookmark.",
        "icon": "BookmarkCheck",
    },
    {
        "code": "heart_keeper",
        "name": "Heart Keeper",
        "description": "Added three comics to your Favourites shelf.",
        "icon": "Heart",
    },
]


def evaluate_user_achievements(db: Session, user_id: int) -> List[Achievement]:
    """Evaluate and award any newly earned reading achievement badges."""
    existing_codes = {
        a.achievement_code
        for a in db.query(Achievement).filter(Achievement.user_id == user_id).all()
    }

    progress_rows = (
        db.query(ReadingProgress).filter(ReadingProgress.user_id == user_id).all()
    )
    completed_count = sum(1 for p in progress_rows if p.completed)
    started_count = len(progress_rows)
    total_minutes = sum(p.minutes_read for p in progress_rows)
    fav_count = db.query(Favourite).filter(Favourite.user_id == user_id).count()
    bookmark_count = db.query(Bookmark).filter(Bookmark.user_id == user_id).count()

    # Also check adventure-category reads
    adventure_started = (
        db.query(ReadingProgress)
        .join(Comic, Comic.id == ReadingProgress.comic_id)
        .filter(
            ReadingProgress.user_id == user_id,
            Comic.category.in_(["Adventure", "Animals", "Fantasy"]),
        )
        .count()
    )

    conditions = {
        "first_story": completed_count >= 1,
        "adventure_explorer": started_count >= 3 or adventure_started >= 3,
        "story_collector": completed_count >= 5,
        "super_reader": total_minutes >= 30 or completed_count >= 10,
        "bookmark_buddy": bookmark_count >= 1,
        "heart_keeper": fav_count >= 3,
    }

    newly_earned: List[Achievement] = []
    for item in ACHIEVEMENT_CATALOG:
        code = item["code"]
        if code not in existing_codes and conditions.get(code, False):
            badge = Achievement(
                user_id=user_id,
                achievement_code=code,
                achievement_name=item["name"],
                description=item["description"],
                badge_icon=item["icon"],
            )
            db.add(badge)
            newly_earned.append(badge)

    if newly_earned:
        db.commit()
        for badge in newly_earned:
            db.refresh(badge)

    return newly_earned
