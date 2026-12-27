import os
import secrets
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1]/".env")

BASE_DIR=Path(__file__).resolve().parents[2]
DATABASE_URL=os.getenv("CROPSE_DATABASE_URL",f"sqlite:///{BASE_DIR/'cropse.db'}")
SECRET_KEY=os.getenv("CROPSE_SECRET_KEY","")
if not SECRET_KEY:
    if os.getenv("CROPSE_ENV", "development").lower() == "production":
        raise RuntimeError("CROPSE_SECRET_KEY must be set in production")
    SECRET_KEY=secrets.token_urlsafe(32)
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=60*24
UPLOAD_DIR=BASE_DIR/"uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
SUPPORTED_LANGUAGES=["en","te","ta","hi","mr","kn","ml"]
MAX_UPLOAD_MB=int(os.getenv("CROPSE_MAX_UPLOAD_MB", "10"))
ALLOWED_ORIGINS=[x.strip() for x in os.getenv("CROPSE_ALLOWED_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",") if x.strip()]
