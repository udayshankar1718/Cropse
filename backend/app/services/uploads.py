from fastapi import HTTPException, UploadFile
from pathlib import Path
from app.config import MAX_UPLOAD_MB

IMAGE_TYPES = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}

async def read_upload(file: UploadFile, *, allow_pdf: bool = False) -> tuple[bytes, str]:
    limit = MAX_UPLOAD_MB * 1024 * 1024
    data = await file.read(limit + 1)
    if len(data) > limit:
        raise HTTPException(413, f"File exceeds the {MAX_UPLOAD_MB} MB limit")
    ctype = (file.content_type or "").lower()
    ext = IMAGE_TYPES.get(ctype)
    valid = ((ctype == "image/jpeg" and data.startswith(b"\xff\xd8\xff")) or
             (ctype == "image/png" and data.startswith(b"\x89PNG\r\n\x1a\n")) or
             (ctype == "image/webp" and len(data) > 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP"))
    if ext and valid:
        return data, ext
    if allow_pdf and ctype == "application/pdf" and data.startswith(b"%PDF-"):
        return data, ".pdf"
    accepted = "JPEG, PNG, or WebP" + (", or PDF" if allow_pdf else "")
    raise HTTPException(415, f"Upload a valid {accepted} file")
