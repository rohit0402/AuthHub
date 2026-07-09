from pydantic import BaseModel, EmailStr

#  same as struct in c++ like struct user{ string name; int age; }  python we can create a
#  user object and assign values to it using basemodel
#EmailStr is used to validate email address
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

#from_attributes is used to convert sqlalchemy model to pydantic model without it pydantic will not be 
#able to read sqlalchemy objects and return python objects and not dictionaries
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = {
        "from_attributes": True
    }

class UserLogin(BaseModel):
    identifier: str
    password:str

class Token(BaseModel):
    access_token: str
    token_type: str