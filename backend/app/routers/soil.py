from fastapi import APIRouter,Depends,UploadFile,File,Form,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import current_user
from app.models.user import User
from app.models.soil import SoilAnalysis
from app.config import UPLOAD_DIR,MAX_UPLOAD_MB
from app.services.soil_service import analyze
from app.services.uploads import read_upload
from pathlib import Path
import uuid,json

router=APIRouter()
@router.get("/history")
def history(user:User=Depends(current_user),db:Session=Depends(get_db)):
    rows=db.query(SoilAnalysis).filter_by(user_id=user.id).order_by(SoilAnalysis.created_at.desc()).limit(100).all()
    return [{"id":r.id,"created_at":r.created_at.isoformat() if r.created_at else None,"soil_values":json.loads(r.extracted_data or "{}"),"recommendations":json.loads(r.recommendations or "{}")} for r in rows]

@router.post("/analyze")
async def soil_analyze(file:UploadFile=File(...),target_crop:str=Form(""),user:User=Depends(current_user),db:Session=Depends(get_db)):
    data,ext=await read_upload(file,allow_pdf=True)
    path=UPLOAD_DIR/f"soil_{user.id}_{uuid.uuid4().hex}{ext}"
    path.write_bytes(data)
    result=analyze(str(path),target_crop or None)
    r=SoilAnalysis(user_id=user.id,image_path=str(path),extracted_data=json.dumps(result.get("soil_values",{})),recommendations=json.dumps(result))
    db.add(r);db.commit()
    return result
