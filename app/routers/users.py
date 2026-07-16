from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from app.database.dependencies import get_db
from app.schemas.user import UserCreate,UserResponse,RefreshResponse,Token, MessageResponse,ForgotPasswordRequest,UpdateProfileRequest,ChangePasswordRequest,ResetPasswordRequest   
from app.services.user_service import create_user,login_user,refresh_access_token,logout_user,verify_email,forgot_password, update_profile,change_password,reset_password
from app.core.security import get_current_user,require_role
from app.models.user import User
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.token import RefreshTokenRequest
from app.core.email import send_reset_password_email
from app.core.logging_config import logger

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
#background_tasks:BackgroundTasks is a dependency fastapi is using to run background tasks its a object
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

#now used OAuth2PaswordRequestForm which is a dependency this form_data:OAuth2PasswordRequestForm=Depends() is  
#same like form_data = OAuth2PasswordRequestForm(request)
@router.post(
    "/login",response_model=Token)
def login(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    return login_user(db,form_data)


@router.get("/me",response_model=UserResponse)
def get_me(current_user:User=Depends(get_current_user)):
    return current_user

@router.post("/refresh",response_model=RefreshResponse)
def refresh(request:RefreshTokenRequest,db:Session=Depends(get_db)):
    return refresh_access_token(db,request.refresh_token)

@router.post("/logout",response_model=MessageResponse)
def logout(request:RefreshTokenRequest,db:Session=Depends(get_db)):
    return logout_user(db,request.refresh_token)

@router.get("/admin")
def admin_dashboard(current_user:User=Depends(require_role("admin"))):
    return {
        "message": f"welcome admin {current_user.username}"
    }

@router.get("/verify-email",response_model=MessageResponse)
def verify_email_route(token:str,db:Session=Depends(get_db)):
    return verify_email(db,token)   

@router.post("/forgot-password")
def forgot_password_route(request:ForgotPasswordRequest,db:Session=Depends(get_db)):
    result=forgot_password(db,request.email)
    if isinstance(result,MessageResponse):
        return result
    
    send_reset_password_email.delay()(result["user"].email,result["reset_password_link"])
    logger.info(f"Password reset link sent to {result['user'].email}")
    return MessageResponse(message="Password reset link sent to your email")

@router.put("/profile",response_model=UserResponse)
def update_profile_route(request:UpdateProfileRequest,user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    return update_profile(db,user,request)

@router.put("/change-password",response_model=MessageResponse)
def change_password_route(request:ChangePasswordRequest,user:User=Depends(get_current_user),db:Session=Depends(get_db)):
    return change_password(db,user,request)

@router.put("/reset-password")
def reset_password_route(token:str,request:ResetPasswordRequest,db:Session=Depends(get_db)):    
    return reset_password(db,token,request.new_password)

