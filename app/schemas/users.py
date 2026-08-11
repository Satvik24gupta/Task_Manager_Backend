from pydantic import BaseModel, Field, ConfigDict
# from app.models.tasks import Task
from app.schemas.tasks import TaskResponse

class UserCreate(BaseModel):
    name: str
    email: str
    password: str = Field(min_length=8)


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    tasks: list[TaskResponse]
    # task_id: int

    model_config = ConfigDict(
        from_attributes = True
    )

class LoginRequest(BaseModel):
    email: str
    password: str


# this is used to send token after successfully logged in
class TokenResponse(BaseModel):
    access_token: str
    # token_type: str