from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Text,Float
from datetime import datetime,timezone
from app.database import Base
class DiseaseObservation(Base):
    __tablename__="disease_observations"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)
    crop_name=Column(String(100),nullable=False)
    day_number=Column(Integer,nullable=False)
    image_path=Column(String(500),nullable=False)
    predicted_disease=Column(String(200))
    severity=Column(String(50))
    confidence=Column(Float)
    advice=Column(Text)
    created_at=Column(DateTime,default=lambda:datetime.now(timezone.utc))
