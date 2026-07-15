from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.user import User
from app.schemas.user import Token, UserCreate, RefreshResponse, MessageResponse,UpdateProfileRequest, ChangePasswordRequest
from app.core.security import hash_password,verify_password,save_refresh_token,create_reset_password_token
from fastapi import HTTPException, status, Depends,BackgroundTasks
from app.core.security import create_access_token,create_refresh_token,create_verification_token
from fastapi.security import OAuth2PasswordRequestForm
from app.models.refresh_token import RefreshToken
from datetime import datetime,timezone
from jose import jwt,JWTError
from app.core.config import settings
from app.core.email import send_email_verification
from app.utils.rate_limiter import is_blocked,record_failed_attempt,reset_failed_attempts,get_remaining_time
from app.core.exceptions import user_not_found,already_exists,too_many_attempts,invalid_credentials,email_not_verified,credential_exception,invalid_token
from app.core.logging_config import logger
from app.tasks.email_tasks import send_email_verification_task

#service job is to create newuser and return created user
#router is responsible for HTTP response and remove password while returning
def create_user(db: Session, user: UserCreate) -> User:
    existing_user=db.query(User).filter(or_(User.email==user.email,User.username==user.username)).first()
    if existing_user:
        already_exists()
    hashed_password=hash_password(user.password)
    new_user=User(username=user.username,email=user.email,phone=user.phone,password=hashed_password,role="user")
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    verification_token = create_verification_token(new_user.id)
    verification_link = (
        f"{settings.BASE_URL}/users/verify-email?token={verification_token}"
    )
    send_email_verification_task.delay(new_user.email,verification_link)
    logger.info(f"User created: {new_user.username}")
    return new_user

def login_user(db:Session, form_data:OAuth2PasswordRequestForm)->Token:
    existing_user=db.query(User).filter(or_(User.email==form_data.username, User.username==form_data.username)).first()
    if not existing_user:
        user_not_found()
    identifier=f"user:{existing_user.id}"
    if is_blocked(identifier):
        ttl=get_remaining_time(identifier)
        too_many_attempts(ttl)
    if not verify_password(form_data.password, existing_user.password):
        # attempts=record_failed_attempt(identifier)
        invalid_credentials()
    if not existing_user.is_active:
        email_not_verified()
    #sub is jwt standard claims saying who is token about i.e userid converting it to string because jwt stores json
    access_token=create_access_token({"sub":str(existing_user.id),"username":existing_user.username,"role":existing_user.role})
    refresh_token=create_refresh_token({"sub":str(existing_user.id),"username":existing_user.username,"role":existing_user.role})
    save_refresh_token(db=db,user_id=existing_user.id,refresh_token=refresh_token)
    db.commit()
    reset_failed_attempts(identifier)
    logger.info(f"User logged in: {existing_user.username}")
    return {"access_token":access_token,"refresh_token":refresh_token,"token_type":"bearer"}

def get_valid_refresh_token(db:Session,refresh_token:str)->RefreshResponse:
    
    try:
        payload=jwt.decode(refresh_token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        user_id=payload.get("sub")
        if user_id is None:
            raise credential_exception
        tokens=db.query(RefreshToken).filter(RefreshToken.user_id==int(user_id),RefreshToken.is_revoked==False).all()
        if not tokens:
            raise credential_exception
        for stored_token in tokens:
            if verify_password(refresh_token,stored_token.token):
                if datetime.utcnow()>stored_token.expires_at:
                    raise credential_exception
                # print(stored_token.__dict__)
                return  stored_token
        raise credential_exception
    except JWTError:
        raise credential_exception

def refresh_access_token(db:Session,refresh_token:str)->RefreshResponse:
    stored_token = get_valid_refresh_token(db, refresh_token)
    user = stored_token.user
    payload = {"sub": str(user.id),"username": user.username,"role":user.rolel}
    new_access_token = create_access_token(payload)
    new_refresh_token=create_refresh_token(payload)
    stored_token.is_revoked=True
    save_refresh_token(db=db,user_id=user.id,refresh_token=new_refresh_token)
    db.commit()
    return RefreshResponse(access_token=new_access_token,refresh_token=new_refresh_token,token_type="bearer",)

def logout_user(db:Session,refresh_token:str)->MessageResponse:
    stored_token=get_valid_refresh_token(db,refresh_token)
    stored_token.is_revoked=True
    db.commit()
    logger.info(f"User logged out: {stored_token.user.username}")
    return MessageResponse(message="logged out")

def verify_email(db:Session,token:str)->MessageResponse:
    try:
        payload=jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        if(payload.get("type")!="email_verification"):
            raise credential_exception
        user_id=payload.get("sub")
        if not user_id:
            raise credential_exception
        user=db.query(User).filter(User.id==int(user_id)).first()
        if not user:
            user_not_found("User not found")
        if user.is_active :
            return MessageResponse(
                message="Email already verified"
            )
        user.is_active=True
        db.commit()
        db.refresh(user)
        logger.info(f"User verified: {user.username}")
        return MessageResponse(message="Email verified")
    except JWTError:
        raise credential_exception()
    
def forgot_password(db:Session,email:str):
    user=db.query(User).filter(User.email==email).first()
    if not user:
        return MessageResponse(message="If user exist with this email then password reset link has been sent to this email")
    reset_password_token=create_reset_password_token(user.id)
    reset_password_link=(
        f"{settings.BASE_URL}/users/reset-password?token={reset_password_token}"
    )

    return {
        "user":user,
        "reset_password_link":reset_password_link
    }

def reset_password(db:Session,token:str,new_password:str)->MessageResponse:
    try:
        decoded_jwt=jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        if(decoded_jwt.get("type")!="reset_password"):
            invalid_token()
        user_id=decoded_jwt.get("sub")
        if user_id is None:
            user_not_found()
        user=db.query(User).filter(User.id==int(user_id)).first()
        if not user:
            user_not_found("User not found")
        hashed_password=hash_password(new_password)
        user.password=hashed_password
        db.query(RefreshToken).filter(RefreshToken.user_id==user.id).update({"is_revoked":True})
        db.commit()
        db.refresh(user)
        logger.info(f"Password reset successfully: {user.username}")
        return MessageResponse(message="Password reset successfully")
    except JWTError:
        credential_exception()

def update_profile(db:Session,user:User,request:UpdateProfileRequest)->MessageResponse:
        if request.username:
            check_username=db.query(User).filter(User.username==request.username,User.id!=user.id).first()
            if check_username:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                )
            user.username=request.username
        if request.email:
            check_email=db.query(User).filter(User.email==request.email,User.id!=user.id).first()
            if check_email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                )
            user.email=request.email
        if request.phone:
            check_phone=db.query(User).filter(User.phone==request.phone,User.id!=user.id).first()
            if check_phone:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                )
            user.phone=request.phone
        db.commit()
        db.refresh(user)
        return user

def change_password(db:Session,user:User,request:ChangePasswordRequest)->MessageResponse:
    if not verify_password(request.old_password,user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Old password is incorrect"
        )
    if verify_password(request.new_password,user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password cannot be same as old password"
        )
    hashed_password=hash_password(request.new_password)
    user.password=hashed_password
    db.query(RefreshToken).filter(RefreshToken.user_id==user.id).update({"is_revoked":True})
    db.commit()
    db.refresh(user)
    logger.info(f"Password changed successfully: {user.username}")
    return MessageResponse(message="Password changed successfully")