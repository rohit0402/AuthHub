from fastapi import HTTPException, status

def user_not_found():
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="user not found",
    )

def invalid_credentials():
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="invalid credentials",
    )



def already_exists():
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="username/email already exists",
    )

def invalid_token():
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="invalid token",
    )

def email_not_verified():
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="email not verified",
    )   

def too_many_attempts(ttl:int):
    raise HTTPException(
        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
        detail=f"too many failed attempts try after  {ttl} seconds",
    )   

def credential_exception():
    raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid",
            headers={"WWW-Authenticate":"Bearer"}
        )