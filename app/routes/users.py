from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.users import User
from app.schemas.users import UserCreate
from app.controllers.users import *

router = APIRouter(
    prefix="/users",
    tags=["User"],
)

@router.get("/")
def getAllUsers(db: Session = Depends(get_db)):
    return getAllUsersController(db)

@router.post("/")
def createUser(user: UserCreate, db: Session = Depends(get_db)):
    return createUserControlelr(db, user)