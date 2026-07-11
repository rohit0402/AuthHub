from sqlalchemy import Column, Integer, String , Boolean
from app.database.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(250 ), unique=True,nullable=False, index=True)
    password = Column(String(255), nullable=False)
    is_active=Column(Boolean,default=True)
    phone = Column(String(20),nullable=True)