from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Text
from datetime import datetime,timezone
from app.database import Base
class SoilAnalysis(Base):
    __tablename__="soil_analyses"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer,ForeignKey("users.id"),nullable=False)
    image_path=Column(String(500),nullable=False)
    extracted_data=Column(Text)
    recommendations=Column(Text)
    created_at=Column(DateTime,default=lambda:datetime.now(timezone.utc))
