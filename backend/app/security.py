from datetime import datetime,timedelta,timezone
from jose import jwt
from passlib.context import CryptContext
from app.config import SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES

pwd=CryptContext(schemes=["bcrypt"],deprecated="auto")
def hash_password(p): return pwd.hash(p)
def verify_password(p,h): return pwd.verify(p,h)
def create_token(uid):
    exp=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode({"sub":str(uid),"exp":exp},SECRET_KEY,algorithm=ALGORITHM)
def decode_token(token): return jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
