from pydantic import BaseModel, EmailStr

#  same as struct in c++ like struct user{ string name; int age; }  python we can create a
#  user object and assign values to it using basemodel
#EmailStr is used to validate email address
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str