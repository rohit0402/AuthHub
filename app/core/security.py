from passlib.context import CryptContext
from jose import jwt,JWTError
from datetime import datetime,timedelta,timezone
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException,status
from app.database.database import SessionLocal
from app.models.user import User
from app.core.config import settings
from sqlalchemy.orm import Session
from app.database.database import get_db


#CryptoContext hashes passwords using bcrypt algorithm
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

def hash_password(password:str)->str:
    return pwd_context.hash(password)

def verify_password(plain_password:str,hashed_password:str)->bool:
    return pwd_context.verify(plain_password,hashed_password)


SECRET_KEY = "HelloWorld"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

#here dict because payload is dictionary beacause we may need admin or if user then don't need admin so it makes flexible
#making coopy first because we don't want to modify original data dictionary by adding expiry time
def create_access_token(data: dict):
    to_encode=data.copy()

    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})

    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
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
        return user_got
    except JWTError:
        raise credential_exception