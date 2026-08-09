from fastapi import APIRouter, Depends
from app.schemas.tasks import TaskCreate
from sqlalchemy.orm import Session

from app.database import get_db
from app.controllers.tasks import *

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.get("/")
def getAllTasks(db: Session = Depends(get_db)):
    # return {
    #     "This is list of all the tasks"
    # }
    return getAllTasksController(db)

@router.get("getById/{id}")
def getTaskById(db: Session = Depends(get_db), id:int = 0):
    return getTaskByIdController(db, id)

@router.post("/")
def creteTask(task: TaskCreate, db:Session = Depends(get_db)):
    return createTaskController(db, task)

# @router.put("/{id}") # Path Parameter
@router.put("/") # Query Parameter
def updateTask(task: TaskCreate, db:Session = Depends(get_db), id:int = 0):
    return updateTaskController(db, task, id)

@router.delete("/")
def deleteTask(db: Session = Depends(get_db), id:int = 0):
    return deleteTaskController(db, id)