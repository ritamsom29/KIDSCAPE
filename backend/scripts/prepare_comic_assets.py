"""
Prepare initial WebP covers, character avatars, sample comic reader pages (pages 01-18),
and downloadable multi-page PDFs for all 5 KIDSCAPE comics.

When you create your own custom comic illustrations, simply place your
`cover.webp` and `pages/page-01.webp ... page-20.webp` files inside
`backend/storage/kidscape-library/comics/<slug>/` and re-run this script
(or run `upload_to_r2.py`) to regenerate the PDFs and upload to Cloudflare R2.
"""

import shutil
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import portrait
from reportlab.pdfgen import canvas

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.services.seed_data import CHARACTERS_DATA, COMICS_DATA  # noqa: E402

STORAGE_DIR = BACKEND_DIR / "storage" / "kidscape-library"
FRONTEND_PUBLIC = BACKEND_DIR.parent / "frontend" / "public" / "images"
ARTIFACT_DIR = Path(
    r"C:\Users\Ritam Som\.gemini\antigravity\brain\08eb12d0-67f5-4910-a550-7299ab54e5bb"
)

COVER_MAP = {
    "little-explorer": "cover_little_explorer_1796280962894.jpg",
    "guardians-of-forest": "cover_guardians_forest_1796280976940.jpg",
    "mystery-of-lost-star": "cover_lost_star_1796280988587.jpg",
    "robot-who-learned-to-smile": "cover_robot_smile_1796281005816.jpg",
    "magical-adventures-of-tenali": "cover_tenali_1796281052511.jpg",
}

PALETTES = {
    "little-explorer": ("#FFF7EC", "#F27D42", "#2D6A4F", "#FFE4D1"),
    "guardians-of-forest": ("#F3FAF5", "#4CA87A", "#1B4332", "#DCF5E8"),
    "mystery-of-lost-star": ("#F4F0FC", "#7B68AE", "#28225A", "#ECE6F9"),
    "robot-who-learned-to-smile": ("#EFF8FE", "#5BA8E6", "#18243E", "#D7F3FF"),
    "magical-adventures-of-tenali": ("#FFF9EB", "#E59838", "#5C2E14", "#FDE68A"),
}


def load_font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> list[str]:
    words = text.split()
    lines = []
    current = ""
    for w in words:
        trial = f"{current} {w}".strip()
        bbox = draw.textbbox((0, 0), trial, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = w
    if current:
        lines.append(current)
    return lines


def draw_stylized_story_page(
    slug: str,
    title: str,
    page_num: int,
    total_pages: int,
    caption: str,
    narration: str,
    cover_img: Image.Image,
    out_path: Path,
) -> None:
    """Create a crisp 900x1200 WebP comic page ready for StPageFlip & PDF export."""
    W, H = 900, 1200
    bg_hex, accent_hex, ink_hex, soft_hex = PALETTES[slug]

    if page_num == 1:
        # Page 1 is the rich illustrated cover page sized cleanly to 900x1200
        page = cover_img.resize((W, H), Image.Resampling.LANCZOS).convert("RGB")
        draw = ImageDraw.Draw(page, "RGBA")
        # Subtle top title banner so cover looks like a printed comic book
        draw.rounded_rectangle(
            [(48, 36), (W - 48, 174)], radius=26, fill=(253, 249, 241, 232), outline=ink_hex, width=4
        )
        title_font = load_font(44, bold=True)
        sub_font = load_font(22, bold=False)
        draw.text((W // 2, 82), title, fill=ink_hex, font=title_font, anchor="mm")
        draw.text(
            (W // 2, 134),
            "KIDSCAPE ORIGINAL EDITION",
            fill=accent_hex,
            font=sub_font,
            anchor="mm",
        )
        page.save(out_path, "WEBP", quality=88)
        return

    page = Image.new("RGB", (W, H), bg_hex)
    draw = ImageDraw.Draw(page, "RGBA")

    # Outer paper border
    draw.rounded_rectangle(
        [(28, 28), (W - 28, H - 28)], radius=24, fill="#FFFFFF", outline="#E8DFCF", width=3
    )

    # Header strip
    head_font = load_font(20, bold=True)
    draw.text((56, 52), title.upper(), fill="#6E7B91", font=head_font)
    draw.text(
        (W - 56, 52),
        f"PAGE {page_num} OF {total_pages}",
        fill=accent_hex,
        font=head_font,
        anchor="ra",
    )

    # Multi-panel comic grid layout (varies across pages)
    layout_variant = page_num % 3
    if layout_variant == 0:
        panels = [
            (54, 96, W - 54, 520),
            (54, 542, 438, 920),
            (462, 542, W - 54, 920),
        ]
    elif layout_variant == 1:
        panels = [
            (54, 96, 438, 490),
            (462, 96, W - 54, 490),
            (54, 512, W - 54, 920),
        ]
    else:
        panels = [
            (54, 96, W - 54, 620),
            (54, 642, W - 54, 920),
        ]

    # Subtle artwork crop preview inside main panel to keep visual continuity with cover
    thumb = cover_img.resize((420, 560), Image.Resampling.LANCZOS)
    for idx, (x1, y1, x2, y2) in enumerate(panels):
        panel_bg = soft_hex if idx % 2 == 0 else bg_hex
        draw.rounded_rectangle(
            [(x1, y1), (x2, y2)], radius=18, fill=panel_bg, outline=ink_hex, width=4
        )
        pw, ph = x2 - x1, y2 - y1
        # Decorative sun/moon/clouds & stylized motif inside each panel
        cx = x1 + pw // 2
        cy = y1 + ph // 2
        if idx == 0:
            crop_box = (
                (page_num * 17) % 100,
                (page_num * 23) % 140,
                min(420, ((page_num * 17) % 100) + 280),
                min(560, ((page_num * 23) % 140) + 280),
            )
            art = thumb.crop(crop_box).resize(
                (min(pw - 32, 320), min(ph - 32, 260)), Image.Resampling.LANCZOS
            )
            ax = x1 + (pw - art.width) // 2
            ay = y1 + (ph - art.height) // 2
            page.paste(art, (ax, ay))
            draw.rounded_rectangle(
                [(ax, ay), (ax + art.width, ay + art.height)],
                radius=14,
                outline=ink_hex,
                width=3,
            )
        else:
            # Illustrated geometric scene motif + speech bubble
            draw.ellipse(
                [(cx - 65, cy - 55), (cx + 65, cy + 55)],
                fill=(255, 255, 255, 190),
                outline=accent_hex,
                width=3,
            )
            badge_font = load_font(22, bold=True)
            draw.text(
                (cx, cy),
                f"Scene {page_num}.{idx + 1}",
                fill=ink_hex,
                font=badge_font,
                anchor="mm",
            )

    # Narration box at bottom (clean cream box, zero overlap)
    draw.rounded_rectangle(
        [(54, 944), (W - 54, 1136)],
        radius=20,
        fill="#FFFDF7",
        outline=ink_hex,
        width=4,
    )
    cap_font = load_font(26, bold=True)
    nar_font = load_font(23, bold=False)
    draw.text((80, 968), caption, fill=accent_hex, font=cap_font)

    lines = wrap_text(draw, narration, nar_font, W - 160)
    y_cursor = 1012
    for line in lines[:3]:
        draw.text((80, y_cursor), line, fill=ink_hex, font=nar_font)
        y_cursor += 34

    page.save(out_path, "WEBP", quality=85)


def build_pdf_from_webp_pages(page_paths: list[Path], pdf_path: Path) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    # 600 x 800 pt (3:4 comic proportions)
    page_size = portrait((600, 800))
    c = canvas.Canvas(str(pdf_path), pagesize=page_size)
    tmp_jpg_dir = pdf_path.parent / "_tmp_pdf"
    tmp_jpg_dir.mkdir(exist_ok=True)

    for idx, webp_path in enumerate(page_paths):
        tmp_jpg = tmp_jpg_dir / f"p_{idx:02d}.jpg"
        with Image.open(webp_path) as im:
            im.convert("RGB").save(tmp_jpg, "JPEG", quality=90)
        c.drawImage(str(tmp_jpg), 0, 0, width=600, height=800)
        c.showPage()

    c.save()
    shutil.rmtree(tmp_jpg_dir, ignore_errors=True)


def main() -> None:
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)
    FRONTEND_PUBLIC.mkdir(parents=True, exist_ok=True)

    # 1. Hero image -> frontend/public/images/hero.webp
    hero_src = ARTIFACT_DIR / "hero_illustration_1796281041578.jpg"
    if hero_src.exists():
        with Image.open(hero_src) as im:
            im.convert("RGB").save(FRONTEND_PUBLIC / "hero.webp", "WEBP", quality=88)
        print("Saved frontend/public/images/hero.webp")

    # 2. Characters -> storage/kidscape-library/characters/<slug>.webp
    char_dir = STORAGE_DIR / "characters"
    char_dir.mkdir(parents=True, exist_ok=True)
    leo_src = ARTIFACT_DIR / "char_leo_1796281130196.jpg"
    if leo_src.exists():
        with Image.open(leo_src) as im:
            im.convert("RGB").resize((520, 520), Image.Resampling.LANCZOS).save(
                char_dir / "leo.webp", "WEBP", quality=88
            )

    # Crop crisp square character badges from generated covers for the other 5 characters
    char_crops = {
        "milo": (COVER_MAP["little-explorer"], (0.60, 0.56, 0.96, 0.88)),
        "luna": (COVER_MAP["little-explorer"], (0.14, 0.24, 0.44, 0.50)),
        "mia": (COVER_MAP["mystery-of-lost-star"], (0.28, 0.34, 0.72, 0.70)),
        "bolt": (COVER_MAP["robot-who-learned-to-smile"], (0.20, 0.32, 0.58, 0.68)),
        "tenali": (COVER_MAP["magical-adventures-of-tenali"], (0.45, 0.28, 0.82, 0.64)),
    }
    for slug, (filename, (lx, ty, rx, by)) in char_crops.items():
        src = ARTIFACT_DIR / filename
        if src.exists():
            with Image.open(src) as im:
                w, h = im.size
                crop = im.crop((int(w * lx), int(h * ty), int(w * rx), int(h * by)))
                crop.convert("RGB").resize((520, 520), Image.Resampling.LANCZOS).save(
                    char_dir / f"{slug}.webp", "WEBP", quality=88
                )
    print("Saved character WebP portraits.")

    # 3. 5 Comics -> cover.webp, pages/page-01..18.webp, comic.pdf
    for comic in COMICS_DATA:
        slug = comic["slug"]
        title = comic["title"]
        beats = comic["story_beats"]
        comic_dir = STORAGE_DIR / "comics" / slug
        pages_dir = comic_dir / "pages"
        pages_dir.mkdir(parents=True, exist_ok=True)

        cover_src = ARTIFACT_DIR / COVER_MAP[slug]
        cover_img = Image.open(cover_src).convert("RGB")
        cover_webp = comic_dir / "cover.webp"
        cover_img.resize((750, 1000), Image.Resampling.LANCZOS).save(
            cover_webp, "WEBP", quality=88
        )

        page_paths = []
        total = len(beats)
        for idx, (caption, narration) in enumerate(beats, start=1):
            p_path = pages_dir / f"page-{idx:02d}.webp"
            if not p_path.exists():
                draw_stylized_story_page(
                    slug=slug,
                    title=title,
                    page_num=idx,
                    total_pages=total,
                    caption=caption,
                    narration=narration,
                    cover_img=cover_img,
                    out_path=p_path,
                )
            page_paths.append(p_path)

        pdf_path = comic_dir / "comic.pdf"
        build_pdf_from_webp_pages(page_paths, pdf_path)
        print(f"Prepared {slug}: {len(page_paths)} WebP pages + PDF ({pdf_path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
