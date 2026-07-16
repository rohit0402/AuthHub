from app.core.security import create_access_token,create_refresh_token,create_verification_token
from jose import jwt, JWTError
from app.core.config import settings
import pytest   

def test_create_access_token_returns_string():
    payload={"sub":"1","username":"user","role":"user"}
    access_token=create_access_token(payload)
    assert isinstance(access_token,str)

def test_access_token_contains_correct_claims():
    payload={"sub":"1","username":"user","role":"user"}
    access_token=create_access_token(payload)
    decode=jwt.decode(access_token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
    assert decode["sub"]=="1"
    assert decode["username"]=="user"
    assert decode["role"]=="user"

def test_verification_token_type():
    verification_token=create_verification_token(1)
    decode=jwt.decode(verification_token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
    assert decode["sub"]=="1"
    assert decode["type"]=="email_verification"

def test_invalid_token_raises_exception():
    invalid_token="invalid_token"
    with pytest.raises(JWTError):
        jwt.decode(invalid_token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])

def test_refresh_token_type():
    refresh_token=create_refresh_token({"sub":1,"username":"user","role":"user"})
    assert isinstance(refresh_token,str)