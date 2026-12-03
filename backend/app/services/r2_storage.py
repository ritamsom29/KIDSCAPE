from pathlib import Path
from typing import Optional
import boto3
from botocore.config import Config

from app.core.config import get_settings


class R2StorageService:
    """
    Cloudflare R2 S3-compatible storage client with automatic local filesystem
    fallback when R2 credentials are not yet configured.
    """

    def __init__(self) -> None:
        self.settings = get_settings()
        self._client = None

    @property
    def is_r2_active(self) -> bool:
        return self.settings.r2_configured

    def _get_client(self):
        if not self.is_r2_active:
            return None
        if self._client is None:
            endpoint_url = (
                f"https://{self.settings.R2_ACCOUNT_ID}.r2.cloudflarestorage.com"
            )
            self._client = boto3.client(
                "s3",
                endpoint_url=endpoint_url,
                aws_access_key_id=self.settings.R2_ACCESS_KEY_ID,
                aws_secret_access_key=self.settings.R2_SECRET_ACCESS_KEY,
                region_name="auto",
                config=Config(signature_version="s3v4"),
            )
        return self._client

    def get_public_url(self, object_key: str) -> str:
        """
        Return public CDN URL (Cloudflare R2) or local FastAPI static URL.
        object_key example: 'comics/little-explorer/cover.webp'
        """
        clean_key = object_key.lstrip("/")
        if self.is_r2_active and self.settings.R2_PUBLIC_URL:
            return f"{self.settings.R2_PUBLIC_URL}/{clean_key}"
        return f"/storage/kidscape-library/{clean_key}"

    def get_local_path(self, object_key: str) -> Path:
        clean_key = object_key.lstrip("/")
        return self.settings.LOCAL_STORAGE_DIR / clean_key

    def upload_file(
        self,
        local_path: Path,
        object_key: str,
        content_type: str = "application/octet-stream",
        cache_control: str = "public, max-age=31536000, immutable",
    ) -> str:
        clean_key = object_key.lstrip("/")
        if self.is_r2_active:
            client = self._get_client()
            client.upload_file(
                str(local_path),
                self.settings.R2_BUCKET_NAME,
                clean_key,
                ExtraArgs={
                    "ContentType": content_type,
                    "CacheControl": cache_control,
                },
            )
        else:
            dest = self.get_local_path(clean_key)
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.resolve() != local_path.resolve():
                dest.write_bytes(local_path.read_bytes())
        return self.get_public_url(clean_key)

    def generate_presigned_upload_url(
        self,
        object_key: str,
        content_type: str = "image/webp",
        expires_in: int = 3600,
    ) -> Optional[str]:
        if not self.is_r2_active:
            return None
        client = self._get_client()
        return client.generate_presigned_url(
            "put_object",
            Params={
                "Bucket": self.settings.R2_BUCKET_NAME,
                "Key": object_key.lstrip("/"),
                "ContentType": content_type,
            },
            ExpiresIn=expires_in,
        )

    def generate_presigned_download_url(
        self,
        object_key: str,
        download_filename: str,
        expires_in: int = 3600,
    ) -> Optional[str]:
        if not self.is_r2_active:
            return None
        client = self._get_client()
        return client.generate_presigned_url(
            "get_object",
            Params={
                "Bucket": self.settings.R2_BUCKET_NAME,
                "Key": object_key.lstrip("/"),
                "ResponseContentDisposition": f'attachment; filename="{download_filename}"',
            },
            ExpiresIn=expires_in,
        )


r2_storage = R2StorageService()
