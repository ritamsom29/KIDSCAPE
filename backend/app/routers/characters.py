from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.character import Character
from app.models.comic import Comic
from app.schemas.comic import CharacterSummary, ComicOut

router = APIRouter(prefix="/api/characters", tags=["Characters"])


@router.get("", response_model=List[CharacterSummary])
def list_characters(db: Session = Depends(get_db)):
    chars = db.query(Character).order_by(Character.id.asc()).all()
    return [CharacterSummary.model_validate(c) for c in chars]


@router.get("/{character_id}")
def get_character(character_id: str, db: Session = Depends(get_db)):
    char = None
    if character_id.isdigit():
        char = db.query(Character).filter(Character.id == int(character_id)).first()
    if not char:
        char = db.query(Character).filter(Character.slug == character_id).first()
    if not char:
        raise HTTPException(status_code=404, detail="Character not found.")

    slugs = [s.strip() for s in char.comic_slugs.split(",") if s.strip()]
    comics = db.query(Comic).filter(Comic.slug.in_(slugs)).all() if slugs else []
    return {
        "character": CharacterSummary.model_validate(char),
        "comics": [ComicOut.model_validate(c) for c in comics],
    }
