from sqlalchemy.orm import Session
from app.models.users import User
from app.schemas.users import UserCreate, UserResponse, LoginRequest, TokenResponse
from app.response import success_response, error_response
from app.auth.authentication import hash_password, verify_password, create_access_token
from fastapi.security import OAuth2PasswordRequestForm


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

def registerUserController(db: Session, user: UserCreate):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        return error_response(
            "Email id already exists",
            {},
            400
        )
    new_user = User(
        name = user.name,
        email = user.email,
        password = hash_password(user.password)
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

def authenticate(db: Session, email: str, password: str):
    existing_user = db.query(User).filter(User.email == email).first()
    if not existing_user:
        # return error_response(
        #     "Invalid credentials",
        #     {},
        #     401
        # )
        return None
    if not verify_password(
        password, existing_user.password
    ):
        print("Test Statement 2")
        return None
    return existing_user


def loginUserController(db: Session, user: LoginRequest):
    # existing_user = db.query(User).filter(User.email == user.username).first()
    existing_user = authenticate(db, user.email, user.password)
    if not existing_user:
        return error_response(
            "Invalid credentials",
            {},
            401
        )
    
    access_token = create_access_token(existing_user.id)
    token_response = TokenResponse.model_validate(
        {
            "access_token":access_token
        }
    )
    # return {
    #     "access_token" : access_token
    # }
    
    return success_response(
        "Successfully Loggedin",
        token_response.model_dump(),
        200
    )

def oAuthLoginController(db: Session, user:OAuth2PasswordRequestForm):
    existing_user = authenticate(db, user.username, user.password)
    print(existing_user)
    if not existing_user:
        return error_response(
            "Invalid credentials",
            {},
            401
        )
    
    access_token = create_access_token(existing_user.id)
    token_response = TokenResponse.model_validate(
        {
            "access_token":access_token
        }
    )
    return {
        "access_token" : access_token
    }