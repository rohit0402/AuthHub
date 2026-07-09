from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.user import User
from app.schemas.user import Token, UserCreate,Userlogin
from app.core.security import hash_password,verify_password
from fastapi import HTTPException, status
from app.core.security import create_access_token

#service job is to create newuser and return created user
#router is responsible for HTTP response and remove password while returning
def create_user(db: Session, user: UserCreate) -> User:
    existing_user=db.query(User).filter(User.email==user.email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    hashed_password=hash_password(user.password)
    new_user=User(username=user.username,email=user.email,password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def login_user(db:Session, user:Userlogin)->Token:
    existing_user=db.query(User).filter(or_(User.email==user.identifier, User.username==user.identifier)).first()
    if not existing_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Credentials")
    if not verify_password(user.password, existing_user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Credentials")
    #sub is jwt standard claims saying who is token about i.e userid converting it to string because jwt stores json
    access_token=create_access_token({"sub":str(existing_user.id),"username":existing_user.username})
    return {"access_token":access_token,"token_type":"bearer"}