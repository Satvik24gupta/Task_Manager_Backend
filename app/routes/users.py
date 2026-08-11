from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User
from app.schemas.users import UserCreate, LoginRequest, TokenResponse
from app.controllers.users import *
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/users",
    tags=["User"],
)

@router.get("/")
def getAllUsers(db: Session = Depends(get_db)):
    return getAllUsersController(db)

@router.post("/register")
def createUser(user: UserCreate, db: Session = Depends(get_db)):
    return registerUserController(db, user)

@router.post("/login", response_model=TokenResponse)
def loginUser(db: Session = Depends(get_db), user: LoginRequest = Depends()):
    return loginUserController(db, user)

@router.post("/oauth-login")
def oAuthLogin(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    return oAuthLoginController(db, form_data)