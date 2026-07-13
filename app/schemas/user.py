from pydantic import BaseModel, EmailStr
#  same as struct in c++ like struct user{ string name; int age; }  python we can create a
#  user object and assign values to it using basemodel
#EmailStr is used to validate email address
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    phone:str
#from_attributes is used to convert sqlalchemy model to pydantic model without it pydantic will not be 
#able to read sqlalchemy objects and return python objects and not dictionaries
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    phone:str
    is_active:bool
    role:str
    model_config = {
        "from_attributes": True
    }
#  now not required because of using OAuth2PasswordRequestForm
# class UserLogin(BaseModel):
#     identifier: str
#     password:str

class Token(BaseModel):
    access_token: str
    token_type: str
    refresh_token:str

class RefreshResponse(BaseModel):
    access_token:str
    refresh_token:str
    token_type:str


class MessageResponse(BaseModel):
    message:str

class ForgotPasswordRequest(BaseModel):
    email:EmailStr

class ResetPasswordRequest(BaseModel):
    token:str
    new_password:str

class UpdateProfileRequest(BaseModel):
    username:str | None=None
    email:EmailStr | None=None
    phone:str | None=None

class ChangePasswordRequest(BaseModel):
    old_password:str
    new_password:str