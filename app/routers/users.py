from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.schemas.user import UserCreate
from app.models.user import User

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

#db: Session = Depends(get_db) fastAPi is calling database session for you like db=get_db() 
@router.post("/signup")
def signup(user:UserCreate, db:Session=Depends(get_db)):
    new_user=User(
        username=user.username,
        email=user.email,
        password=user.password,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "message": "User created successfully",
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
    }