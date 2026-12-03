from collections import Counter
from fastapi import APIRouter, Depends
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.core.security import require_parent_role
from app.database.session import get_db
from app.models.achievement import Achievement
from app.models.comic import Comic
from app.models.favourite import Favourite
from app.models.progress import ReadingProgress
from app.models.user import User
from app.schemas.auth import UserOut
from app.schemas.comic import ComicOut
from app.schemas.library import AchievementOut, ParentSettingsIn, ProgressOut

router = APIRouter(prefix="/api/parent", tags=["Parent Dashboard"])


@router.get("/overview")
def get_parent_overview(
    db: Session = Depends(get_db),
    parent_user: User = Depends(require_parent_role),
):
    # Aggregate across the parent's linked family/child reader activity (demo child + parent's own)
    family_users = db.query(User).filter(
        (User.id == parent_user.id)
        | (User.child_name == parent_user.child_name)
    ).all()
    user_ids = [u.id for u in family_users]

    progress_rows = (
        db.query(ReadingProgress)
        .filter(ReadingProgress.user_id.in_(user_ids))
        .order_by(desc(ReadingProgress.updated_at))
        .all()
    )

    # Deduplicate by comic_id keeping most recent activity
    seen_comics = {}
    for p in progress_rows:
        if p.comic_id not in seen_comics:
            seen_comics[p.comic_id] = p

    unique_progress = list(seen_comics.values())
    total_minutes = sum(p.minutes_read for p in unique_progress)
    completed_list = [p for p in unique_progress if p.completed]

    fav_rows = (
        db.query(Favourite).filter(Favourite.user_id.in_(user_ids)).all()
    )
    cat_counter = Counter()
    for p in unique_progress:
        if p.comic:
            cat_counter[p.comic.category] += 1
    for f in fav_rows:
        if f.comic:
            cat_counter[f.comic.category] += 1

    favourite_categories = [
        {"category": cat, "score": count}
        for cat, count in cat_counter.most_common()
    ]

    achievements = (
        db.query(Achievement)
        .filter(Achievement.user_id.in_(user_ids))
        .order_by(desc(Achievement.earned_at))
        .all()
    )

    total_catalog = db.query(Comic).count()

    return {
        "parent": UserOut.model_validate(parent_user),
        "stats": {
            "total_minutes_read": total_minutes,
            "completed_comics_count": len(completed_list),
            "in_progress_count": len(unique_progress) - len(completed_list),
            "total_catalog_comics": total_catalog,
            "daily_goal_minutes": parent_user.daily_goal_minutes,
            "achievements_count": len(achievements),
        },
        "favourite_categories": favourite_categories,
        "reading_progress": [
            ProgressOut(
                id=p.id,
                comic_id=p.comic_id,
                current_page=p.current_page,
                completed=p.completed,
                minutes_read=p.minutes_read,
                updated_at=p.updated_at,
                comic=ComicOut.model_validate(p.comic) if p.comic else None,
            )
            for p in unique_progress
        ],
        "achievements": [AchievementOut.model_validate(a) for a in achievements],
    }


@router.patch("/settings", response_model=UserOut)
def update_parent_settings(
    payload: ParentSettingsIn,
    db: Session = Depends(get_db),
    parent_user: User = Depends(require_parent_role),
):
    if payload.child_name is not None:
        parent_user.child_name = payload.child_name.strip()
    if payload.daily_goal_minutes is not None:
        parent_user.daily_goal_minutes = payload.daily_goal_minutes
    if payload.narration_enabled is not None:
        parent_user.narration_enabled = payload.narration_enabled
    if payload.safe_mode_only is not None:
        parent_user.safe_mode_only = payload.safe_mode_only

    db.commit()
    db.refresh(parent_user)
    return UserOut.model_validate(parent_user)
