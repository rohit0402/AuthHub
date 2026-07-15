from passlib.context import CryptContext
from jose import jwt,JWTError
from datetime import datetime,timedelta,timezone
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException,status
from app.database.database import SessionLocal
from app.models.user import User
from app.core.config import settings
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.models.refresh_token import RefreshToken

#CryptoContext hashes passwords using bcrypt algorithm
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

def hash_password(password:str)->str:
    return pwd_context.hash(password)

def verify_password(plain_password:str,hashed_password:str)->bool:
    return pwd_context.verify(plain_password,hashed_password)



#here dict because payload is dictionary beacause we may need admin or if user then don't need admin so it makes flexible
#making copy first because we don't want to modify original data dictionary by adding expiry time
def create_access_token(data: dict):
    to_encode=data.copy()

    expire=datetime.now(timezone.utc)+timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})

    encoded_jwt=jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return encoded_jwt


def create_refresh_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp":expire})

    encoded_jwt=jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return encoded_jwt


def save_refresh_token(db:Session,user_id:int,refresh_token:str)->None:
    hashed_refresh_token=hash_password(refresh_token)
    expires_at=datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    new_refresh_token=RefreshToken(user_id=user_id,token=hashed_refresh_token,expires_at=expires_at)
    db.add(new_refresh_token)
    
def create_verification_token(user_id:int)->str:
    expires_at=datetime.now(timezone.utc)+timedelta(minutes=settings.VERIFICATION_TOKEN_EXPIRE_MINUTES)
    payload={"sub":str(user_id),"exp":expires_at,"type":"email_verification"}
    encoded_jwt=jwt.encode(payload,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return encoded_jwt

def create_reset_password_token(user_id:int)->str:
    expires_at=datetime.now(timezone.utc)+timedelta(minutes=settings.RESET_PASSWORD_TOKEN_EXPIRE_MINUTES)
    payload={"sub":str(user_id),"exp":expires_at,"type":"reset_password"}
    encoded_jwt=jwt.encode(payload,settings.SECRET_KEY,algorithm=[settings.ALGORITHM])
    return encoded_jwt

#oauth2_scheme is an instance of OAuth2PasswordBearer, which is a class provided by FastAPI that implements the 
# OAuth2 password flow by providing a way to extract the access token from the Authorization header of incoming requests.
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/users/login")

#depends is fastapi dependency injection system allows reusable components such as database session or authentication
#to be automatically executed and injected into endpoint functions.
#token:str=Depends(oauth2_scheme) means that the token parameter will be automatically populated with the value of the 
# Authorization header in the incoming request, which is expected to contain a bearer token.
#suppose request comes GET /users/me Authorization:" " Bearer abc.xyz.123 then fastapi automatically 
#does tokoen=abc.xyz.123 and pass it to get_current_user function
def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    credential_exception=HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate":"Bearer"}
        )
    try:
        payload=jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        user_id=payload.get("sub")
        if user_id is None:
            raise credential_exception
        user_got=db.query(User).filter(User.id==int(user_id)).first()
        if not user_got:
            raise credential_exception

        if not user_got.is_active:
            raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user",
        )
        return user_got
    except JWTError:
        raise credential_exception
    

def require_role(required_role:str):
    def  checker(current_user:User=Depends(get_current_user)):
        if current_user.role!=required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient privileges",
            )
        return current_user 
    return checker

