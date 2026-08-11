from sqlalchemy.orm import Session
from app.schemas.tasks import TaskCreate, TaskResponse
from app.models.tasks import Task
from app.models.users import User
from app.response import success_response, error_response

def createTaskController(db:Session, task:TaskCreate, current_user : User):
    try:
        new_task = Task(
            title = task.title,
            desc = task.desc,
            status = task.status,
            user_id = current_user.id
        )

        db.add(new_task)
        db.commit()
        db.refresh(new_task)

        task_response = TaskResponse.model_validate(new_task)
        return success_response("Tasks added successfully", task_response.model_dump(), 201)
    except Exception as e:
        return error_response(
            message=f"Something went wrong !!",
            data={},
            status_code=500,
            err = str(e)
        )

def getAllTasksController(db: Session, current_user : User):
    try:
        all_tasks = db.query(Task).filter(Task.user == current_user).order_by(Task.id.desc()).all()

        task_response = [
            TaskResponse.model_validate(task).model_dump()
            for task in all_tasks
        ]

        return success_response("Tasks fetched successfully", task_response, 200)
    except Exception as e:
        return error_response(
            message=f"Something went wrong !!",
            data={},
            status_code=500,
            err = str(e)
        )

def getTaskByIdController(db: Session, id:int, current_user : User):
    try:
        task = db.query(Task).filter(Task.id == id).first()
        if not task:
            return error_response(
                message="Task not found",
                data={},
                status_code= 404
            )

        if task.user != current_user:
            return error_response(
                message="You are not a authorized person to perform this task",
                data={},
                status_code= 403
            )
        task_response = TaskResponse.model_validate(task)

        return success_response(
            "Task fetched successfully", task_response.model_dump(), 200
        )
    except Exception as e:
        return error_response(
            message=f"Something went wrong !!",
            data={},
            status_code=500,
            err = str(e)
        )


def updateTaskController(db: Session, updated_task: TaskCreate, id:int, current_user : User):
    try:
        task = db.query(Task).filter(Task.id == id).first()
        if not task:
            return error_response(
                message="Task not found",
                data={},
                status_code= 404
            )
        if task.user != current_user:
            return error_response(
                message="You are not a authorized person to perform this task",
                data={},
                status_code= 403
            )
        task.title = updated_task.title
        # task.desc = updated_task.desc
        task.status = updated_task.status
        updated_data = updated_task.model_dump(exclude_unset=True)
        if "desc" in updated_data:
            task.desc = updated_task.desc

        db.commit()
        db.refresh(task)

        task_response = TaskResponse.model_validate(task)

        return success_response(
            "Task updated successfully", task_response.model_dump(), 200
        )
    except Exception as e:
        return error_response(
            message=f"Something went wrong !!",
            data={},
            status_code=500,
            err = str(e)
        )

def deleteTaskController(db: Session, id, current_user: User):
    try:
        task = db.query(Task).filter(Task.id == id).first()
        if not task:
            return error_response(
                message="Task not found",
                data={},
                status_code= 404
            )
        if not task:
            return error_response(
                message="Task not found",
                data={},
                status_code= 404
            )
        if task.user != current_user:
            return error_response(
                message="You are not a authorized person to perform this task",
                data={},
                status_code= 403
            )
        task_response = TaskResponse.model_validate(task)
        db.delete(task)
        db.commit()

        return success_response(
            "Task deleted successfully",
            task_response.model_dump(),
            200
        )
    except Exception as e:
        return error_response(
            message=f"Something went wrong !!",
            data={},
            status_code=500,
            err = str(e)
        )