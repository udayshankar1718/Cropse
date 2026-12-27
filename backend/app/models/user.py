from sqlalchemy import Column,Integer,String,DateTime
from datetime import datetime,timezone
from app.database import Base
class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True)
    name=Column(String(120),nullable=False)
    plot_number=Column(String(80),unique=True,nullable=False,index=True)
    password_hash=Column(String(255),nullable=False)
    language=Column(String(10),default="en")
    role=Column(String(20),nullable=False,default="farmer")
    created_at=Column(DateTime,default=lambda:datetime.now(timezone.utc))
