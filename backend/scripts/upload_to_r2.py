"""
Upload all local KIDSCAPE WebP images and comic PDFs in `backend/storage/kidscape-library`
to Cloudflare R2 preserving the exact bucket key hierarchy.

Requires R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET_NAME, R2_PUBLIC_URL
to be configured in `backend/.env`.
"""

import mimetypes
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_DIR))

from app.core.config import get_settings  # noqa: E402
from app.services.r2_storage import r2_storage  # noqa: E402


def upload_all() -> None:
    settings = get_settings()
    if not r2_storage.is_r2_active:
        print(
            "ERROR: Cloudflare R2 credentials are not configured in backend/.env.\n"
            "Set R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET_NAME, and R2_PUBLIC_URL first."
        )
        sys.exit(1)

    root = settings.LOCAL_STORAGE_DIR
    files = [p for p in root.rglob("*") if p.is_file()]
    print(f"Uploading {len(files)} files to Cloudflare R2 bucket '{settings.R2_BUCKET_NAME}'...")

    for file_path in files:
        rel_key = file_path.relative_to(root).as_posix()
        ext = file_path.suffix.lower()
        if ext == ".webp":
            content_type = "image/webp"
            cache_control = "public, max-age=31536000, immutable"
        elif ext == ".pdf":
            content_type = "application/pdf"
            cache_control = "public, max-age=86400"
        else:
            content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
            cache_control = "public, max-age=86400"

        url = r2_storage.upload_file(
            local_path=file_path,
            object_key=rel_key,
            content_type=content_type,
            cache_control=cache_control,
        )
        print(f"  -> {rel_key} => {url}")

    print("Cloudflare R2 upload complete!")


if __name__ == "__main__":
    upload_all()
