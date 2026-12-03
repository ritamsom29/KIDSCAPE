from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.core.config import get_settings
from app.core.security import require_parent_role
from app.models.user import User
from app.services.r2_storage import r2_storage

router = APIRouter(prefix="/api/storage", tags=["Cloud Storage"])


class PresignUploadRequest(BaseModel):
    object_key: str
    content_type: str = "image/webp"


@router.get("/status")
def storage_status():
    settings = get_settings()
    return {
        "database_backend": "supabase_postgresql" if settings.IS_POSTGRES else "sqlite_local_fallback",
        "storage_backend": "cloudflare_r2" if r2_storage.is_r2_active else "local_static_fallback",
        "r2_bucket": settings.R2_BUCKET_NAME if r2_storage.is_r2_active else None,
    }


@router.post("/presign-upload")
def create_presigned_upload(
    payload: PresignUploadRequest,
    _parent: User = Depends(require_parent_role),
):
    if not r2_storage.is_r2_active:
        raise HTTPException(
            status_code=503,
            detail="Cloudflare R2 credentials are not configured in .env. Running in local storage mode.",
        )
    url = r2_storage.generate_presigned_upload_url(
        object_key=payload.object_key,
        content_type=payload.content_type,
    )
    return {
        "upload_url": url,
        "public_url": r2_storage.get_public_url(payload.object_key),
        "object_key": payload.object_key,
    }
