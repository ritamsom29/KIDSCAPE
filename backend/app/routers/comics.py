import io
import json
import re
import shutil
import tempfile
from pathlib import Path
from typing import List, Optional

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile, status
from fastapi.responses import FileResponse, RedirectResponse
from PIL import Image
from reportlab.lib.pagesizes import portrait
from reportlab.pdfgen import canvas
from sqlalchemy import desc, or_
from sqlalchemy.orm import Session

from app.core.security import get_current_user, require_admin_role
from app.database.session import get_db
from app.models.category import Category
from app.models.character import Character
from app.models.comic import Comic
from app.models.comic_page import ComicPage
from app.models.favourite import Favourite
from app.models.progress import ReadingProgress
from app.models.user import User
from app.schemas.comic import (
    CategoryOut,
    CharacterSummary,
    ComicDetailOut,
    ComicOut,
    ComicPageOut,
)
from app.services.r2_storage import r2_storage
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/comics", tags=["Comics"])


class CategoryCreateIn(BaseModel):
    name: str = Field(..., min_length=2, max_length=80)
    description: str = Field(default="", max_length=300)
    color: str = Field(default="#ECE6F9", max_length=30)


def _enrich_comics(
    comics: List[Comic], db: Session, current_user: Optional[User]
) -> List[ComicOut]:
    fav_ids = set()
    progress_map = {}
    if current_user:
        fav_ids = {
            f.comic_id
            for f in db.query(Favourite).filter(Favourite.user_id == current_user.id).all()
        }
        for p in (
            db.query(ReadingProgress)
            .filter(ReadingProgress.user_id == current_user.id)
            .all()
        ):
            progress_map[p.comic_id] = p

    result: List[ComicOut] = []
    for comic in comics:
        item = ComicOut.model_validate(comic)
        item.is_favourite = comic.id in fav_ids
        if comic.id in progress_map:
            item.current_page = progress_map[comic.id].current_page
            item.completed = progress_map[comic.id].completed
        result.append(item)
    return result


def _find_comic(db: Session, comic_ref: str) -> Comic:
    comic = None
    if comic_ref.isdigit():
        comic = db.query(Comic).filter(Comic.id == int(comic_ref)).first()
    if not comic:
        comic = db.query(Comic).filter(Comic.slug == comic_ref).first()
    if not comic:
        raise HTTPException(status_code=404, detail="Comic book not found.")
    return comic


@router.get("/categories", response_model=List[CategoryOut])
def get_categories(db: Session = Depends(get_db)):
    cats = db.query(Category).order_by(Category.id.asc()).all()
    comics = db.query(Comic).all()
    counts = {}
    for c in comics:
        counts[c.category] = counts.get(c.category, 0) + 1

    return [
        CategoryOut(
            id=cat.id,
            name=cat.name,
            slug=cat.slug,
            comic_count=counts.get(cat.name, 0),
            description=cat.description,
            color=cat.color,
        )
        for cat in cats
    ]


@router.post("/categories", response_model=CategoryOut, status_code=status.HTTP_201_CREATED)
def create_category(
    payload: CategoryCreateIn,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin_role),
):
    name = payload.name.strip()
    slug = _slugify(name)
    existing = db.query(Category).filter(
        or_(Category.slug == slug, Category.name.ilike(name))
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail=f"Category '{name}' already exists.")

    cat = Category(
        name=name,
        slug=slug,
        description=payload.description.strip() or f"Stories in {name}.",
        color=payload.color.strip() or "#ECE6F9",
    )
    db.add(cat)
    db.commit()
    db.refresh(cat)
    return CategoryOut(
        id=cat.id,
        name=cat.name,
        slug=cat.slug,
        comic_count=0,
        description=cat.description,
        color=cat.color,
    )


@router.delete("/categories/{category_id}", status_code=status.HTTP_200_OK)
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin_role),
):
    cat = db.query(Category).filter(Category.id == category_id).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Category not found.")
    db.delete(cat)
    db.commit()
    return {"deleted": True, "id": category_id}


@router.get("", response_model=List[ComicOut])
def list_comics(
    q: Optional[str] = Query(default=None, description="Search title or description"),
    category: Optional[str] = Query(default=None),
    age_group: Optional[str] = Query(default=None),
    sort: str = Query(default="popular", pattern="^(popular|newest|title)$"),
    trending: Optional[bool] = Query(default=None),
    limit: Optional[int] = Query(default=None, ge=1, le=50),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    query = db.query(Comic)

    if q and q.strip():
        term = f"%{q.strip()}%"
        query = query.filter(
            or_(
                Comic.title.ilike(term),
                Comic.description.ilike(term),
                Comic.category.ilike(term),
                Comic.subtitle.ilike(term),
            )
        )

    if category and category.lower() != "all":
        query = query.filter(Comic.category.ilike(category.strip()))

    if age_group and age_group.lower() != "all":
        query = query.filter(Comic.age_group == age_group.strip())

    if trending is True:
        query = query.filter(Comic.is_trending.is_(True))

    if sort == "newest":
        query = query.order_by(desc(Comic.created_at), desc(Comic.id))
    elif sort == "title":
        query = query.order_by(Comic.title.asc())
    else:
        query = query.order_by(desc(Comic.popularity_score), desc(Comic.id))

    if limit:
        query = query.limit(limit)

    comics = query.all()
    return _enrich_comics(comics, db, current_user)


class ReorderComicsIn(BaseModel):
    ordered_ids: List[int]


@router.post("/reorder", status_code=status.HTTP_200_OK)
def reorder_comics(
    payload: ReorderComicsIn,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin_role),
):
    """Admin-only: Set exact display order for Home Page and Popular sort."""
    total = len(payload.ordered_ids)
    for idx, cid in enumerate(payload.ordered_ids):
        comic = db.query(Comic).filter(Comic.id == cid).first()
        if comic:
            comic.popularity_score = (total - idx) * 10 + 100
    db.commit()
    return {"reordered": total}


@router.get("/{comic_id}", response_model=ComicDetailOut)
def get_comic_details(
    comic_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    comic = _find_comic(db, comic_id)
    enriched = _enrich_comics([comic], db, current_user)[0]

    all_chars = db.query(Character).all()
    matching_chars = [
        CharacterSummary.model_validate(ch)
        for ch in all_chars
        if comic.slug in [s.strip() for s in ch.comic_slugs.split(",")]
    ]

    related_rows = (
        db.query(Comic)
        .filter(Comic.id != comic.id)
        .order_by(desc(Comic.popularity_score))
        .limit(4)
        .all()
    )
    related = _enrich_comics(related_rows, db, current_user)

    return ComicDetailOut(
        **enriched.model_dump(),
        characters=matching_chars,
        related_comics=related,
    )


@router.get("/{comic_id}/pages", response_model=List[ComicPageOut])
def get_comic_pages(
    comic_id: str,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    comic = _find_comic(db, comic_id)
    pages = (
        db.query(ComicPage)
        .filter(ComicPage.comic_id == comic.id)
        .order_by(ComicPage.page_number.asc())
        .all()
    )
    return [ComicPageOut.model_validate(p) for p in pages]


@router.get("/{comic_id}/download")
def download_comic_pdf(
    comic_id: str,
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    comic = _find_comic(db, comic_id)
    object_key = f"comics/{comic.slug}/comic.pdf"
    filename = f"{comic.slug}-kidscape.pdf"

    presigned = r2_storage.generate_presigned_download_url(object_key, filename)
    if presigned:
        return RedirectResponse(url=presigned)

    local_pdf = r2_storage.get_local_path(object_key)
    if not local_pdf.exists():
        raise HTTPException(
            status_code=404,
            detail="PDF file not yet uploaded for this comic.",
        )
    return FileResponse(
        path=str(local_pdf),
        media_type="application/pdf",
        filename=filename,
    )


def _slugify(title: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return base or "custom-comic"


def _convert_image_bytes_to_webp(raw_bytes: bytes, dest_webp: Path, max_width: int = 1200) -> None:
    with Image.open(io.BytesIO(raw_bytes)) as im:
        rgb = im.convert("RGB")
        if rgb.width > max_width:
            ratio = max_width / float(rgb.width)
            rgb = rgb.resize((max_width, int(rgb.height * ratio)), Image.Resampling.LANCZOS)
        rgb.save(dest_webp, "WEBP", quality=88)


def _build_pdf_from_images(webp_paths: List[Path], pdf_path: Path) -> None:
    page_w, page_h = 600, 800
    c = canvas.Canvas(str(pdf_path), pagesize=portrait((page_w, page_h)))
    tmp_dir = pdf_path.parent / "_tmp_upload_pdf"
    tmp_dir.mkdir(exist_ok=True)
    try:
        for idx, wp in enumerate(webp_paths):
            jpg_path = tmp_dir / f"p_{idx:03d}.jpg"
            with Image.open(wp) as im:
                rgb = im.convert("RGB")
                rgb.save(jpg_path, "JPEG", quality=90)
                iw, ih = rgb.size
            scale = min(page_w / float(iw), page_h / float(ih))
            dw, dh = iw * scale, ih * scale
            dx, dy = (page_w - dw) / 2.0, (page_h - dh) / 2.0
            c.drawImage(str(jpg_path), dx, dy, width=dw, height=dh)
            c.showPage()
        c.save()
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


@router.post("/upload", response_model=ComicOut, status_code=status.HTTP_201_CREATED)
async def upload_image_only_comic(
    title: str = Form(..., min_length=2, max_length=200),
    description: str = Form(..., min_length=5),
    category: str = Form("Indian Mythology"),
    age_group: str = Form("6-12"),
    subtitle: Optional[str] = Form(None),
    reading_minutes: Optional[int] = Form(None),
    is_trending: bool = Form(False),
    popularity_score: Optional[int] = Form(None),
    narration_texts: Optional[str] = Form(None),
    cover: Optional[UploadFile] = File(None),
    pages: List[UploadFile] = File(...),
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin_role),
):
    """
    Admin-only: Create a new comic book using ONLY uploaded page images (and an optional cover image).
    Automatically converts images to WebP, builds a downloadable PDF, uploads to R2/local storage,
    and saves metadata + pages in Supabase PostgreSQL / SQLite.
    """
    if not pages:
        raise HTTPException(status_code=400, detail="Please upload at least 1 comic page image.")

    base_slug = _slugify(title)
    slug = base_slug
    counter = 2
    while db.query(Comic).filter(Comic.slug == slug).first():
        slug = f"{base_slug}-{counter}"
        counter += 1

    parsed_narrations: List[str] = []
    if narration_texts:
        try:
            loaded = json.loads(narration_texts)
            if isinstance(loaded, list):
                parsed_narrations = [str(x) for x in loaded]
        except Exception:
            parsed_narrations = [line.strip() for line in narration_texts.splitlines() if line.strip()]

    work_dir = Path(tempfile.mkdtemp(prefix=f"kidscape_{slug}_"))
    try:
        webp_pages: List[Path] = []
        page_urls: List[str] = []

        for idx, upload_file in enumerate(pages, start=1):
            raw = await upload_file.read()
            if not raw:
                continue
            webp_path = work_dir / f"page-{idx:02d}.webp"
            try:
                _convert_image_bytes_to_webp(raw, webp_path, max_width=1200)
            except Exception as exc:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid image file '{upload_file.filename}': {exc}",
                )
            webp_pages.append(webp_path)
            url = r2_storage.upload_file(
                local_path=webp_path,
                object_key=f"comics/{slug}/pages/page-{idx:02d}.webp",
                content_type="image/webp",
            )
            page_urls.append(url)

        if not webp_pages:
            raise HTTPException(status_code=400, detail="No readable page images were provided.")

        cover_path = work_dir / "cover.webp"
        if cover and cover.filename:
            cover_raw = await cover.read()
            try:
                _convert_image_bytes_to_webp(cover_raw, cover_path, max_width=900)
            except Exception as exc:
                raise HTTPException(status_code=400, detail=f"Invalid cover image: {exc}")
        else:
            shutil.copyfile(webp_pages[0], cover_path)

        cover_url = r2_storage.upload_file(
            local_path=cover_path,
            object_key=f"comics/{slug}/cover.webp",
            content_type="image/webp",
        )

        pdf_path = work_dir / "comic.pdf"
        _build_pdf_from_images(webp_pages, pdf_path)
        pdf_url = r2_storage.upload_file(
            local_path=pdf_path,
            object_key=f"comics/{slug}/comic.pdf",
            content_type="application/pdf",
            cache_control="public, max-age=86400",
        )

        total_pages = len(webp_pages)
        est_mins = reading_minutes if reading_minutes and reading_minutes > 0 else max(4, round(total_pages * 0.6))

        comic = Comic(
            slug=slug,
            title=title.strip(),
            subtitle=subtitle.strip() if subtitle else None,
            description=description.strip(),
            cover_url=cover_url,
            pdf_url=pdf_url,
            category=category.strip(),
            age_group=age_group.strip(),
            page_count=total_pages,
            reading_duration=f"{est_mins} mins",
            reading_minutes=est_mins,
            popularity_score=popularity_score if popularity_score is not None else 95,
            is_trending=is_trending,
            is_popular=True,
            accent_color="#E59838" if "indian" in category.lower() else "#F27D42",
        )
        db.add(comic)
        db.commit()
        db.refresh(comic)

        for idx, p_url in enumerate(page_urls, start=1):
            nar = parsed_narrations[idx - 1] if idx - 1 < len(parsed_narrations) else ""
            db.add(
                ComicPage(
                    comic_id=comic.id,
                    page_number=idx,
                    image_url=p_url,
                    panel_caption=f"{comic.title} — Page {idx}",
                    narration_text=nar,
                )
            )
        db.commit()

        return ComicOut.model_validate(comic)
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)


@router.patch("/{comic_id}", response_model=ComicOut)
async def update_comic(
    comic_id: str,
    title: Optional[str] = Form(None),
    subtitle: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    category: Optional[str] = Form(None),
    age_group: Optional[str] = Form(None),
    is_trending: Optional[bool] = Form(None),
    popularity_score: Optional[int] = Form(None),
    page_mode: str = Form("append"),  # append | replace
    narration_texts: Optional[str] = Form(None),
    cover: Optional[UploadFile] = File(None),
    pages: Optional[List[UploadFile]] = File(None),
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin_role),
):
    """Admin-only: Edit any existing comic's metadata, cover, pages, or narration."""
    comic = _find_comic(db, comic_id)
    slug = comic.slug

    if title is not None and title.strip():
        comic.title = title.strip()
    if subtitle is not None:
        comic.subtitle = subtitle.strip() or None
    if description is not None and description.strip():
        comic.description = description.strip()
    if category is not None and category.strip():
        comic.category = category.strip()
    if age_group is not None and age_group.strip():
        comic.age_group = age_group.strip()
    if is_trending is not None:
        comic.is_trending = is_trending
    if popularity_score is not None:
        comic.popularity_score = popularity_score

    work_dir = Path(tempfile.mkdtemp(prefix=f"kidscape_edit_{slug}_"))
    try:
        if cover and cover.filename:
            cover_raw = await cover.read()
            cover_path = work_dir / "cover.webp"
            _convert_image_bytes_to_webp(cover_raw, cover_path, max_width=900)
            comic.cover_url = r2_storage.upload_file(
                local_path=cover_path,
                object_key=f"comics/{slug}/cover.webp",
                content_type="image/webp",
            )

        valid_uploads = [p for p in (pages or []) if p and p.filename]
        if valid_uploads:
            if page_mode == "replace":
                db.query(ComicPage).filter(ComicPage.comic_id == comic.id).delete()
                db.commit()
                start_num = 1
            else:
                max_page = (
                    db.query(ComicPage)
                    .filter(ComicPage.comic_id == comic.id)
                    .order_by(desc(ComicPage.page_number))
                    .first()
                )
                start_num = (max_page.page_number + 1) if max_page else 1

            for offset, upload_file in enumerate(valid_uploads):
                page_num = start_num + offset
                raw = await upload_file.read()
                if not raw:
                    continue
                webp_path = work_dir / f"page-{page_num:02d}.webp"
                _convert_image_bytes_to_webp(raw, webp_path, max_width=1200)
                p_url = r2_storage.upload_file(
                    local_path=webp_path,
                    object_key=f"comics/{slug}/pages/page-{page_num:02d}.webp",
                    content_type="image/webp",
                )
                db.add(
                    ComicPage(
                        comic_id=comic.id,
                        page_number=page_num,
                        image_url=p_url,
                        panel_caption=f"{comic.title} — Page {page_num}",
                        narration_text="",
                    )
                )
            db.commit()

            all_pages = (
                db.query(ComicPage)
                .filter(ComicPage.comic_id == comic.id)
                .order_by(ComicPage.page_number.asc())
                .all()
            )
            comic.page_count = len(all_pages)
            est_mins = max(4, round(comic.page_count * 0.6))
            comic.reading_minutes = est_mins
            comic.reading_duration = f"{est_mins} mins"

            # Rebuild PDF locally from local pages if available
            local_pages = [
                r2_storage.get_local_path(f"comics/{slug}/pages/page-{p.page_number:02d}.webp")
                for p in all_pages
            ]
            existing_local = [lp for lp in local_pages if lp.exists()]
            if existing_local:
                pdf_path = work_dir / "comic.pdf"
                _build_pdf_from_images(existing_local, pdf_path)
                comic.pdf_url = r2_storage.upload_file(
                    local_path=pdf_path,
                    object_key=f"comics/{slug}/comic.pdf",
                    content_type="application/pdf",
                    cache_control="public, max-age=86400",
                )

        if narration_texts is not None and narration_texts.strip():
            lines = [line.strip() for line in narration_texts.splitlines() if line.strip()]
            ordered_pages = (
                db.query(ComicPage)
                .filter(ComicPage.comic_id == comic.id)
                .order_by(ComicPage.page_number.asc())
                .all()
            )
            for idx, page_row in enumerate(ordered_pages):
                if idx < len(lines):
                    page_row.narration_text = lines[idx]

        db.commit()
        db.refresh(comic)
        return ComicOut.model_validate(comic)
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)


@router.delete("/{comic_id}", status_code=status.HTTP_200_OK)
def delete_comic(
    comic_id: str,
    db: Session = Depends(get_db),
    _admin: User = Depends(require_admin_role),
):
    comic = _find_comic(db, comic_id)
    slug = comic.slug
    db.delete(comic)
    db.commit()
    local_dir = r2_storage.get_local_path(f"comics/{slug}")
    if local_dir.exists():
        shutil.rmtree(local_dir, ignore_errors=True)
    return {"deleted": True, "slug": slug}

