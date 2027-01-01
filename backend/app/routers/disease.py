from fastapi import APIRouter,Depends,UploadFile,File,Form,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import current_user
from app.models.user import User
from app.models.disease import DiseaseObservation
from app.config import UPLOAD_DIR,MAX_UPLOAD_MB
from app.services.disease_service import analyze,progression
from app.services.uploads import read_upload
from pathlib import Path
import uuid

router=APIRouter()
@router.get("/history")
def history(user:User=Depends(current_user),db:Session=Depends(get_db)):
    rows=db.query(DiseaseObservation).filter_by(user_id=user.id).order_by(DiseaseObservation.created_at.desc()).limit(100).all()
    return [{"id":r.id,"crop_name":r.crop_name,"day_number":r.day_number,"predicted_disease":r.predicted_disease,"severity":r.severity,"confidence":r.confidence,"created_at":r.created_at.isoformat() if r.created_at else None} for r in rows]

@router.post("/observe")
async def observe(file:UploadFile=File(...),crop_name:str=Form(...),day_number:int=Form(...),symptoms:str=Form(""),user:User=Depends(current_user),db:Session=Depends(get_db)):
    if day_number not in [1,2,3,4]: raise HTTPException(400,"Monitoring day must be 1 to 4")
    data,ext=await read_upload(file)
    path=UPLOAD_DIR/f"disease_{user.id}_{uuid.uuid4().hex}{ext}"
    path.write_bytes(data)
    r=analyze(str(path),crop_name,symptoms)
    row=DiseaseObservation(user_id=user.id,crop_name=crop_name,day_number=day_number,image_path=str(path),predicted_disease=r.get("predicted_disease"),severity=r.get("severity"),confidence=r.get("confidence"),advice=r.get("advice"))
    db.add(row);db.commit()
    r["day_number"]=day_number
    return r

@router.get("/monitor/{crop_name}")
def monitor(crop_name:str,user:User=Depends(current_user),db:Session=Depends(get_db)):
    rows=db.query(DiseaseObservation).filter_by(user_id=user.id,crop_name=crop_name).order_by(DiseaseObservation.day_number).all()
    return progression([{"day":r.day_number,"severity":r.severity,"disease":r.predicted_disease} for r in rows])
