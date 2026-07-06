from fastapi import APIRouter
from app.schemas.user import UserCreate
# because of this all end points will be prefixed with /users like router.get("/") will be router.get("/users")
router=APIRouter(
    prefix="/users",
    tags=["users"]
)
# every fastapi route is start with a decorator @
@router.get("/")
def get_users():
    return {
        "message": "working"
    }

@router.post("/signup")
def signup(user:UserCreate):
    return {
        "message": "signup successful",
        "user": user
    }