from datetime import datetime, timezone
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import desc
from sqlalchemy.orm import Session

from app.core.security import get_current_user
from app.database.session import get_db
from app.models.achievement import Achievement
from app.models.bookmark import Bookmark
from app.models.comic import Comic
from app.models.favourite import Favourite
from app.models.progress import ReadingProgress
from app.models.user import User
from app.schemas.comic import ComicOut
from app.schemas.library import (
    AchievementOut,
    BookmarkCreateIn,
    BookmarkOut,
    FavouriteOut,
    FavouriteToggleIn,
    LibrarySummaryOut,
    ProgressOut,
    ProgressUpdateIn,
)
from app.services.achievements import evaluate_user_achievements

router = APIRouter(prefix="/api", tags=["Library & Progress"])


def _progress_to_out(p: ReadingProgress, fav_ids: set) -> ProgressOut:
    comic_out = None
    if p.comic:
        comic_out = ComicOut.model_validate(p.comic)
        comic_out.is_favourite = p.comic_id in fav_ids
        comic_out.current_page = p.current_page
        comic_out.completed = p.completed
    return ProgressOut(
        id=p.id,
        comic_id=p.comic_id,
        current_page=p.current_page,
        completed=p.completed,
        minutes_read=p.minutes_read,
        updated_at=p.updated_at,
        comic=comic_out,
    )


@router.get("/progress", response_model=List[ProgressOut])
def list_progress(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    fav_ids = {
        f.comic_id
        for f in db.query(Favourite).filter(Favourite.user_id == current_user.id).all()
    }
    rows = (
        db.query(ReadingProgress)
        .filter(ReadingProgress.user_id == current_user.id)
        .order_by(desc(ReadingProgress.updated_at))
        .all()
    )
    return [_progress_to_out(r, fav_ids) for r in rows]


@router.post("/progress")
def upsert_progress(
    payload: ProgressUpdateIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    comic = db.query(Comic).filter(Comic.id == payload.comic_id).first()
    if not comic:
        raise HTTPException(status_code=404, detail="Comic not found.")

    clamped_page = min(max(1, payload.current_page), comic.page_count)
    is_completed = (
        payload.completed
        if payload.completed is not None
        else (clamped_page >= comic.page_count)
    )

    row = (
        db.query(ReadingProgress)
        .filter(
            ReadingProgress.user_id == current_user.id,
            ReadingProgress.comic_id == comic.id,
        )
        .first()
    )
    if row:
        row.current_page = clamped_page
        row.completed = row.completed or is_completed
        if payload.minutes_read is not None:
            row.minutes_read = max(row.minutes_read, payload.minutes_read)
        else:
            row.minutes_read = min(row.minutes_read + 1, comic.reading_minutes + 20)
        row.updated_at = datetime.now(timezone.utc)
    else:
        row = ReadingProgress(
            user_id=current_user.id,
            comic_id=comic.id,
            current_page=clamped_page,
            completed=is_completed,
            minutes_read=payload.minutes_read if payload.minutes_read is not None else 1,
        )
        db.add(row)

    db.commit()
    db.refresh(row)

    new_badges = evaluate_user_achievements(db, current_user.id)
    fav_ids = {
        f.comic_id
        for f in db.query(Favourite).filter(Favourite.user_id == current_user.id).all()
    }

    return {
        "progress": _progress_to_out(row, fav_ids),
        "new_achievements": [AchievementOut.model_validate(b) for b in new_badges],
    }


@router.get("/favourites", response_model=List[FavouriteOut])
def list_favourites(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    rows = (
        db.query(Favourite)
        .filter(Favourite.user_id == current_user.id)
        .order_by(desc(Favourite.created_at))
        .all()
    )
    result = []
    for row in rows:
        c_out = ComicOut.model_validate(row.comic) if row.comic else None
        if c_out:
            c_out.is_favourite = True
        result.append(
            FavouriteOut(
                id=row.id,
                comic_id=row.comic_id,
                created_at=row.created_at,
                comic=c_out,
            )
        )
    return result


@router.post("/favourites")
def toggle_favourite(
    payload: FavouriteToggleIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    comic = db.query(Comic).filter(Comic.id == payload.comic_id).first()
    if not comic:
        raise HTTPException(status_code=404, detail="Comic not found.")

    existing = (
        db.query(Favourite)
        .filter(
            Favourite.user_id == current_user.id,
            Favourite.comic_id == comic.id,
        )
        .first()
    )
    if existing:
        db.delete(existing)
        db.commit()
        return {"comic_id": comic.id, "is_favourite": False, "new_achievements": []}

    fav = Favourite(user_id=current_user.id, comic_id=comic.id)
    db.add(fav)
    db.commit()
    new_badges = evaluate_user_achievements(db, current_user.id)
    return {
        "comic_id": comic.id,
        "is_favourite": True,
        "new_achievements": [AchievementOut.model_validate(b) for b in new_badges],
    }


@router.delete("/favourites/{comic_id}")
def remove_favourite(
    comic_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    existing = (
        db.query(Favourite)
        .filter(
            Favourite.user_id == current_user.id,
            Favourite.comic_id == comic_id,
        )
        .first()
    )
    if existing:
        db.delete(existing)
        db.commit()
    return {"comic_id": comic_id, "is_favourite": False}


@router.get("/bookmarks", response_model=List[BookmarkOut])
def list_bookmarks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    rows = (
        db.query(Bookmark)
        .filter(Bookmark.user_id == current_user.id)
        .order_by(desc(Bookmark.created_at))
        .all()
    )
    return [
        BookmarkOut(
            id=b.id,
            comic_id=b.comic_id,
            page_number=b.page_number,
            note=b.note,
            created_at=b.created_at,
            comic=ComicOut.model_validate(b.comic) if b.comic else None,
        )
        for b in rows
    ]


@router.post("/bookmarks")
def create_bookmark(
    payload: BookmarkCreateIn,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    comic = db.query(Comic).filter(Comic.id == payload.comic_id).first()
    if not comic:
        raise HTTPException(status_code=404, detail="Comic not found.")

    existing = (
        db.query(Bookmark)
        .filter(
            Bookmark.user_id == current_user.id,
            Bookmark.comic_id == comic.id,
            Bookmark.page_number == payload.page_number,
        )
        .first()
    )
    if existing:
        db.delete(existing)
        db.commit()
        return {"bookmarked": False, "bookmark": None, "new_achievements": []}

    bm = Bookmark(
        user_id=current_user.id,
        comic_id=comic.id,
        page_number=min(payload.page_number, comic.page_count),
        note=payload.note or f"Page {payload.page_number}",
    )
    db.add(bm)
    db.commit()
    db.refresh(bm)
    new_badges = evaluate_user_achievements(db, current_user.id)

    return {
        "bookmarked": True,
        "bookmark": BookmarkOut(
            id=bm.id,
            comic_id=bm.comic_id,
            page_number=bm.page_number,
            note=bm.note,
            created_at=bm.created_at,
            comic=ComicOut.model_validate(comic),
        ),
        "new_achievements": [AchievementOut.model_validate(b) for b in new_badges],
    }


@router.delete("/bookmarks/{bookmark_id}")
def delete_bookmark(
    bookmark_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    bm = (
        db.query(Bookmark)
        .filter(Bookmark.id == bookmark_id, Bookmark.user_id == current_user.id)
        .first()
    )
    if not bm:
        raise HTTPException(status_code=404, detail="Bookmark not found.")
    db.delete(bm)
    db.commit()
    return {"deleted": True, "id": bookmark_id}


@router.get("/achievements", response_model=List[AchievementOut])
def list_achievements(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    rows = (
        db.query(Achievement)
        .filter(Achievement.user_id == current_user.id)
        .order_by(desc(Achievement.earned_at))
        .all()
    )
    return [AchievementOut.model_validate(a) for a in rows]


@router.get("/library/summary", response_model=LibrarySummaryOut)
def get_library_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    fav_rows = (
        db.query(Favourite)
        .filter(Favourite.user_id == current_user.id)
        .order_by(desc(Favourite.created_at))
        .all()
    )
    fav_ids = {f.comic_id for f in fav_rows}

    progress_rows = (
        db.query(ReadingProgress)
        .filter(ReadingProgress.user_id == current_user.id)
        .order_by(desc(ReadingProgress.updated_at))
        .all()
    )
    progress_out = [_progress_to_out(p, fav_ids) for p in progress_rows]

    currently_reading = [p for p in progress_out if not p.completed]
    completed_comics = [p for p in progress_out if p.completed]

    fav_comics = []
    for f in fav_rows:
        if f.comic:
            c = ComicOut.model_validate(f.comic)
            c.is_favourite = True
            fav_comics.append(c)

    bookmarks = list_bookmarks(db=db, current_user=current_user)
    achievements = list_achievements(db=db, current_user=current_user)

    return LibrarySummaryOut(
        currently_reading=currently_reading,
        completed_comics=completed_comics,
        favourites=fav_comics,
        bookmarks=bookmarks,
        achievements=achievements,
        history=progress_out,
    )
