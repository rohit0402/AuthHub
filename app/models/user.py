from sqlalchemy import Column, Integer, String , Boolean
from app.database.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100),unique=True, nullable=False)
    email = Column(String(250 ), unique=True,nullable=False, index=True)
    password = Column(String(255), nullable=False)
    is_active=Column(Boolean,default=False,nullable=False)
    phone = Column(String(20),nullable=True)
    refresh_tokens=relationship("RefreshToken",back_populates="user",cascade="all,delete-orphan")
    role=Column(String(20),default="user",nullable=False)
    #without cascade all delete orphan is user account got deleted then all tokens in refresh_token become orphan and eat memmory