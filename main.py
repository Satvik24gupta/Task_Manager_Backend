from fastapi import FastAPI
from app.routes.tasks import router as tasksRoutes
from app.routes.users import router as usersRoutes
# from app.models.tasks import Base
# from app.database import engine
app = FastAPI()

app.include_router(tasksRoutes)
app.include_router(usersRoutes)

# Base.metadata.create_all(bind = engine)

@app.get('/')
def home():
    return {
        "msg":"Welcome to home page"
    }