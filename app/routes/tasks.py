from fastapi import APIRouter, Depends
from app.schemas.tasks import TaskCreate
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.users import User
from app.controllers.tasks import *
from app.auth.authentication import get_current_user

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.get("/")
def getAllTasks(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # return {
    #     "This is list of all the tasks"
    # }
    return getAllTasksController(db, current_user)

@router.get("getById/{id}")
def getTaskById(db: Session = Depends(get_db), id:int = 0, current_user: User = Depends(get_current_user)):
    return getTaskByIdController(db, id, current_user)

@router.post("/")
def creteTask(task: TaskCreate, db:Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return createTaskController(db, task, current_user)

# @router.put("/{id}") # Path Parameter
@router.put("/") # Query Parameter
def updateTask(task: TaskCreate, db:Session = Depends(get_db), id:int = 0, current_user: User = Depends(get_current_user)):
    return updateTaskController(db, task, id, current_user)

@router.delete("/")
def deleteTask(db: Session = Depends(get_db), id:int = 0, current_user: User = Depends(get_current_user)):
    return deleteTaskController(db, id, current_user)