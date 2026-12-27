from fastapi import APIRouter,Depends,HTTPException
import secrets
import uuid
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.auth import RegisterIn,LoginIn
from app.security import hash_password,verify_password,create_token
from app.dependencies import current_user
from app.config import SUPPORTED_LANGUAGES
from pydantic import BaseModel,Field,field_validator

router=APIRouter()
@router.post("/guest")
def guest_session(db:Session=Depends(get_db)):
    # Create an unlisted per-browser identity so the app works without a signup form.
    u=User(name="Guest Farmer",plot_number=f"guest-{uuid.uuid4().hex}",password_hash=hash_password(secrets.token_urlsafe(32)),language="en")
    db.add(u);db.commit();db.refresh(u)
    return {"access_token":create_token(u.id),"token_type":"bearer"}

@router.post("/register")
def register(data:RegisterIn,db:Session=Depends(get_db)):
    if data.language not in SUPPORTED_LANGUAGES: raise HTTPException(400,"Unsupported language")
    if db.query(User).filter_by(plot_number=data.plot_number.strip()).first(): raise HTTPException(409,"Land plot number already has an account")
    u=User(name=data.name.strip(),plot_number=data.plot_number.strip(),password_hash=hash_password(data.password),language=data.language)
    db.add(u);db.commit();db.refresh(u)
    return {"access_token":create_token(u.id),"token_type":"bearer"}
@router.post("/login")
def login(data:LoginIn,db:Session=Depends(get_db)):
    u=db.query(User).filter_by(plot_number=data.plot_number.strip()).first()
    if not u or not verify_password(data.password,u.password_hash): raise HTTPException(401,"Invalid plot number or password")
    return {"access_token":create_token(u.id),"token_type":"bearer"}
@router.get("/me")
def me(user:User=Depends(current_user)):
    return {"id":user.id,"name":user.name,"plot_number":user.plot_number,"language":user.language,"role":user.role}

class ProfileIn(BaseModel):
    name:str=Field(min_length=1,max_length=120)
    language:str=Field(min_length=2,max_length=10)
class PasswordIn(BaseModel):
    current_password:str=Field(min_length=1,max_length=72)
    new_password:str=Field(min_length=8,max_length=100)
    @field_validator("new_password")
    @classmethod
    def _limit(cls,value):
        if len(value.encode("utf-8"))>72: raise ValueError("Password must be at most 72 UTF-8 bytes")
        return value

@router.patch("/me")
def update_me(data:ProfileIn,user:User=Depends(current_user),db:Session=Depends(get_db)):
    if data.language not in SUPPORTED_LANGUAGES: raise HTTPException(400,"Unsupported language")
    user.name=data.name.strip(); user.language=data.language; db.commit()
    return {"id":user.id,"name":user.name,"plot_number":user.plot_number,"language":user.language,"role":user.role}

@router.post("/password")
def change_password(data:PasswordIn,user:User=Depends(current_user),db:Session=Depends(get_db)):
    if not verify_password(data.current_password,user.password_hash): raise HTTPException(400,"Current password is incorrect")
    user.password_hash=hash_password(data.new_password); db.commit()
    return {"message":"Password changed. Sign in again on other devices."}
