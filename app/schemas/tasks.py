from pydantic import BaseModel, ConfigDict
from typing import Optional

class TaskCreate(BaseModel):
    title: str
    desc: Optional[str] = None
    status: bool = False
    # user_id : int # this will be reomved after authentication part is done. Then user_id will be fetched from the current_user

class TaskResponse(BaseModel):
    id: int
    title: str
    desc: Optional[str] = None
    status: bool
    user_id: int

    model_config = ConfigDict(
        from_attributes = True
    )
