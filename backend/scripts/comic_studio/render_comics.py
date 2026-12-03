"""
KIDSCAPE Comic Studio Renderer
1. Generates a consistent Character Reference Sheet WebP for each of the 5 comics.
2. Renders all 17 interior comic pages (pages 02-18) per comic using Playwright + Chrome
   into crisp 900x1200 WebP files with varied comic panel layouts, speech bubbles,
   narration captions, consistent SVG character rigs, and rich scenic backgrounds.
3. Rebuilds all 5 complete multi-page comic.pdf files and updates SQLite narration_text.
"""

import html
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

STUDIO_DIR = Path(__file__).resolve().parent
SCRIPTS_DIR = STUDIO_DIR.parent
BACKEND_DIR = SCRIPTS_DIR.parent
sys.path.insert(0, str(BACKEND_DIR))
sys.path.insert(0, str(SCRIPTS_DIR))

from app.database.session import SessionLocal  # noqa: E402
from app.models.comic import Comic  # noqa: E402
from app.models.comic_page import ComicPage  # noqa: E402
from prepare_comic_assets import build_pdf_from_webp_pages  # noqa: E402
from comic_studio.backgrounds_svg import render_background  # noqa: E402
from comic_studio.characters_rig import render_character  # noqa: E402
from comic_studio.comic_scripts_1_3 import (  # noqa: E402
    COMIC_1_PAGES,
    COMIC_2_PAGES,
    COMIC_3_BUILT,
)
from comic_studio.comic_scripts_4_5 import COMIC_4_PAGES, COMIC_5_PAGES  # noqa: E402

STORAGE_DIR = BACKEND_DIR / "storage" / "kidscape-library"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

COMIC_SPECS = {
    "little-explorer": {
        "title": "The Little Explorer",
        "accent": "#F27D42",
        "bg": "#FFF8EE",
        "pages": COMIC_1_PAGES,
        "cast": ["leo", "milo", "luna"],
    },
    "guardians-of-forest": {
        "title": "The Guardians of the Forest",
        "accent": "#4CA87A",
        "bg": "#F3FAF5",
        "pages": COMIC_2_PAGES,
        "cast": ["barnaby", "ollie", "pip", "clover"],
    },
    "mystery-of-lost-star": {
        "title": "The Mystery of the Lost Star",
        "accent": "#7B68AE",
        "bg": "#F5F2FC",
        "pages": COMIC_3_BUILT,
        "cast": ["mia", "pippin", "ollie"],
    },
    "robot-who-learned-to-smile": {
        "title": "The Robot Who Learned to Smile",
        "accent": "#5BA8E6",
        "bg": "#EFF8FE",
        "pages": COMIC_4_PAGES,
        "cast": ["bolt", "maya"],
    },
    "magical-adventures-of-tenali": {
        "title": "The Magical Adventures of Tenali",
        "accent": "#E59838",
        "bg": "#FFF9EB",
        "pages": COMIC_5_PAGES,
        "cast": ["tenali", "king"],
    },
}


def get_layout_rects(layout: str) -> list[tuple[int, int, int, int]]:
    """Return list of (x, y, w, h) within 836x1082 canvas."""
    W, H, G = 836, 1082, 20
    if layout == "top_wide_2":
        hw = (W - G) // 2
        return [(0, 0, W, 516), (0, 536, hw, H - 536), (hw + G, 536, hw, H - 536)]
    if layout == "2_top_bottom_wide":
        hw = (W - G) // 2
        return [(0, 0, hw, 496), (hw + G, 0, hw, 496), (0, 516, W, H - 516)]
    if layout == "2x2":
        hw = (W - G) // 2
        hh = (H - G) // 2
        return [(0, 0, hw, hh), (hw + G, 0, hw, hh), (0, hh + G, hw, hh), (hw + G, hh + G, hw, hh)]
    if layout == "left_tall_2":
        lw = 414
        rw = W - lw - G
        hh = (H - G) // 2
        return [(0, 0, lw, H), (lw + G, 0, rw, hh), (lw + G, hh + G, rw, hh)]
    if layout == "right_tall_2":
        lw = 402
        rw = W - lw - G
        hh = (H - G) // 2
        return [(0, 0, lw, hh), (0, hh + G, lw, hh), (lw + G, 0, rw, H)]
    if layout == "3_rows":
        rh = (H - 2 * G) // 3
        return [(0, 0, W, rh), (0, rh + G, W, rh), (0, 2 * (rh + G), W, H - 2 * (rh + G))]
    return [(0, 0, W, H)]


def build_panel_html(panel: dict, rect: tuple[int, int, int, int], accent: str) -> str:
    x, y, w, h = rect
    bg_svg = render_background(panel["bg"], w, h)

    # Scale characters generously so they anchor the lower half of each panel cleanly
    base_scale = min(w / 250.0, h / 310.0)
    base_scale = max(1.15, min(1.85, base_scale))

    chars_svg = []
    for ch in panel.get("chars", []):
        name, rx, ry, cscale, flip, expr, *rest = ch
        pose = rest[0] if len(rest) >= 1 else "standing"
        prop = rest[1] if len(rest) >= 2 else ""
        cx = w * rx
        cy = max(h * 0.58, h * (ry - 0.05))
        chars_svg.append(
            render_character(
                name=name,
                x=cx,
                y=cy,
                scale=cscale * base_scale,
                flip=flip,
                expr=expr,
                pose=pose,
                prop=prop,
            )
        )

    narration = html.escape(panel.get("narration", ""))
    nar_html = ""
    if narration:
        nar_html = f"""
        <div class="narration-box" style="border-left: 5px solid {accent};">
          {narration}
        </div>
        """

    bubbles_html = ""
    bubbles = panel.get("bubbles", [])
    for idx, (side, text, _speaker) in enumerate(bubbles[:2]):
        pos_style = "left: 14px;" if side == "left" else "right: 14px;"
        top_px = 68 + idx * 66 if narration else 16 + idx * 66
        tail_cls = "tail-left" if side == "left" else "tail-right"
        bubbles_html += f"""
        <div class="speech-bubble {tail_cls}" style="{pos_style} top: {top_px}px;">
          {html.escape(text)}
        </div>
        """

    return f"""
    <div class="panel" style="left:{x}px; top:{y}px; width:{w}px; height:{h}px;">
      <svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" class="panel-svg">
        {bg_svg}
        {''.join(chars_svg)}
      </svg>
      {nar_html}
      {bubbles_html}
    </div>
    """


def build_page_html(slug: str, spec: dict, page_data: dict) -> str:
    page_num = page_data["page"]
    layout = page_data["layout"]
    rects = get_layout_rects(layout)
    panels = page_data["panels"]

    panels_html = []
    for i, rect in enumerate(rects):
        panel = panels[min(i, len(panels) - 1)]
        panels_html.append(build_panel_html(panel, rect, spec["accent"]))

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 900px;
    height: 1200px;
    background: {spec['bg']};
    font-family: 'Segoe UI', 'Calibri', Arial, sans-serif;
    color: #18243E;
    overflow: hidden;
    padding: 24px 32px;
  }}
  .header {{
    height: 44px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 10px;
    padding: 0 4px;
  }}
  .comic-title {{
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #5D6A82;
  }}
  .chapter-title {{
    font-size: 16px;
    font-weight: 800;
    color: {spec['accent']};
  }}
  .page-pill {{
    background: #FFFFFF;
    border: 2.5px solid #18243E;
    border-radius: 999px;
    padding: 3px 13px;
    font-size: 13px;
    font-weight: 800;
    color: #18243E;
  }}
  .canvas {{
    position: relative;
    width: 836px;
    height: 1082px;
  }}
  .panel {{
    position: absolute;
    border: 3.5px solid #18243E;
    border-radius: 18px;
    overflow: hidden;
    background: #FFFDF8;
    box-shadow: 0 6px 0 rgba(24, 36, 62, 0.12);
  }}
  .panel-svg {{
    display: block;
    width: 100%;
    height: 100%;
  }}
  .narration-box {{
    position: absolute;
    top: 10px;
    left: 12px;
    right: 12px;
    background: rgba(255, 253, 245, 0.95);
    border: 2.5px solid #18243E;
    border-radius: 10px;
    padding: 7px 12px;
    font-size: 13.5px;
    font-weight: 700;
    line-height: 1.3;
    color: #18243E;
    box-shadow: 0 2px 6px rgba(24, 36, 62, 0.12);
  }}
  .speech-bubble {{
    position: absolute;
    max-width: 72%;
    background: #FFFFFF;
    border: 2.6px solid #18243E;
    border-radius: 18px;
    padding: 8px 13px;
    font-size: 14px;
    font-weight: 800;
    line-height: 1.25;
    color: #18243E;
    box-shadow: 0 3px 0 rgba(24, 36, 62, 0.15);
  }}
  .speech-bubble::after {{
    content: "";
    position: absolute;
    bottom: -10px;
    width: 14px;
    height: 12px;
    background: #FFFFFF;
    border-right: 2.6px solid #18243E;
    border-bottom: 2.6px solid #18243E;
    transform: rotate(45deg);
  }}
  .tail-left::after {{ left: 24px; }}
  .tail-right::after {{ right: 24px; }}
</style>
</head>
<body>
  <div class="header">
    <span class="comic-title">{html.escape(spec['title'])}</span>
    <span class="chapter-title">{html.escape(page_data['title'])}</span>
    <span class="page-pill">Page {page_num}</span>
  </div>
  <div class="canvas">
    {''.join(panels_html)}
  </div>
</body>
</html>"""


def build_reference_sheet_html(slug: str, spec: dict) -> str:
    rows_html = []
    for char_name in spec["cast"]:
        cells = []
        for expr in ("happy", "curious", "laughing"):
            svg_inner = render_character(char_name, 90, 95, scale=0.82, expr=expr)
            cells.append(
                f"""
                <div class="expr-card">
                  <svg viewBox="0 0 180 210" width="160" height="186">{svg_inner}</svg>
                  <span>{expr.title()}</span>
                </div>
                """
            )
        rows_html.append(
            f"""
            <div class="char-row">
              <h3>{char_name.upper()}</h3>
              <div class="expr-grid">{''.join(cells)}</div>
            </div>
            """
        )

    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; }}
  body {{ width: 900px; height: 1200px; margin: 0; background: {spec['bg']}; font-family: 'Segoe UI', Arial, sans-serif; padding: 32px; color: #18243E; }}
  h1 {{ font-size: 28px; margin-bottom: 4px; }}
  p {{ color: #5D6A82; margin-bottom: 18px; font-weight: 600; }}
  .char-row {{ background: #FFF; border: 3px solid #18243E; border-radius: 20px; padding: 12px 18px; margin-bottom: 14px; }}
  .char-row h3 {{ color: {spec['accent']}; margin-bottom: 6px; font-size: 16px; }}
  .expr-grid {{ display: flex; gap: 16px; justify-content: space-around; }}
  .expr-card {{ text-align: center; background: #FDF9F1; border-radius: 14px; padding: 6px 12px; border: 2px solid #E5DAC4; }}
  .expr-card span {{ display: block; font-weight: 700; font-size: 13px; }}
</style></head>
<body>
  <h1>Character Reference Sheet: {html.escape(spec['title'])}</h1>
  <p>Consistent proportions, clothing, colours & expressions before panel production</p>
  {''.join(rows_html)}
</body></html>"""


def render_all():
    ref_dir = STORAGE_DIR / "characters"
    ref_dir.mkdir(parents=True, exist_ok=True)
    tmp_png = BACKEND_DIR / "storage" / "_tmp_render.png"

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
        page = browser.new_page(viewport={"width": 900, "height": 1200}, device_scale_factor=1.2)

        for slug, spec in COMIC_SPECS.items():
            # 1. Character reference sheet
            page.set_content(build_reference_sheet_html(slug, spec), wait_until="load")
            page.screenshot(path=str(tmp_png))
            with Image.open(tmp_png) as im:
                im.convert("RGB").resize((900, 1200), Image.Resampling.LANCZOS).save(
                    ref_dir / f"{slug}_ref_sheet.webp", "WEBP", quality=86
                )

            # 2. Interior pages 02..18
            comic_dir = STORAGE_DIR / "comics" / slug
            pages_dir = comic_dir / "pages"
            pages_dir.mkdir(parents=True, exist_ok=True)

            for page_data in spec["pages"]:
                p_num = page_data["page"]
                html_str = build_page_html(slug, spec, page_data)
                page.set_content(html_str, wait_until="load")
                page.screenshot(path=str(tmp_png))
                out_webp = pages_dir / f"page-{p_num:02d}.webp"
                with Image.open(tmp_png) as im:
                    im.convert("RGB").resize((900, 1200), Image.Resampling.LANCZOS).save(
                        out_webp, "WEBP", quality=88
                    )

            # 3. Rebuild complete PDF (pages 01..18)
            all_page_paths = sorted(pages_dir.glob("page-*.webp"))
            pdf_path = comic_dir / "comic.pdf"
            build_pdf_from_webp_pages(all_page_paths, pdf_path)
            print(f"Rendered {slug}: {len(all_page_paths)} pages + ref sheet + PDF ({pdf_path.stat().st_size // 1024} KB)")

        browser.close()

    if tmp_png.exists():
        tmp_png.unlink()

    # 4. Sync narration text & panel captions in SQLite DB
    db = SessionLocal()
    try:
        for slug, spec in COMIC_SPECS.items():
            comic = db.query(Comic).filter(Comic.slug == slug).first()
            if not comic:
                continue
            for page_data in spec["pages"]:
                p_num = page_data["page"]
                nar_parts = []
                for panel in page_data["panels"]:
                    if panel.get("narration"):
                        nar_parts.append(panel["narration"])
                    for _side, btext, speaker in panel.get("bubbles", []):
                        nar_parts.append(f"{speaker.title()} says: {btext}")
                full_narration = " ".join(nar_parts)
                row = (
                    db.query(ComicPage)
                    .filter(ComicPage.comic_id == comic.id, ComicPage.page_number == p_num)
                    .first()
                )
                if row:
                    row.panel_caption = page_data["title"]
                    row.narration_text = full_narration
        db.commit()
        print("Synced page captions and narration text in database.")
    finally:
        db.close()


if __name__ == "__main__":
    render_all()
