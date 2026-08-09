from sqlalchemy.orm import Session
from app.models.users import User
from app.schemas.users import UserCreate, UserResponse
from app.response import success_response

def getAllUsersController(db: Session):
    users = db.query(User).all()
    user_response = [
        UserResponse.model_validate(user).model_dump()
        for user in users
    ]

    return success_response(
        "users fetched successfully",
        user_response,
        200
    )

def createUserControlelr(db: Session, user: UserCreate):
    new_user = User(
        name = user.name,
        email = user.email,
        password = user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    user_response = UserResponse.model_validate(new_user)

    return success_response(
        "user created successfully",
        user_response.model_dump(),
        200
    )