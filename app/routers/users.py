from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.schemas.user import UserCreate,UserResponse,Userlogin,Token
from app.services.user_service import create_user,login_user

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

# here because of UserResponse password is already removed 
#db: Session = Depends(get_db) fastAPi is calling database session for you like db=get_db()
@router.post(
    "/signup",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def signup(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    return create_user(db, user)

@router.post(
    "/login",response_model=Token)
def login(user:Userlogin,db:Session=Depends(get_db)):
    return login_user(db,user)