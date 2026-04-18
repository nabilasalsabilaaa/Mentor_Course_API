from fastapi import FastAPI
from database import engine, Base
from models import mentor, course, student, regist
from routers import mentor
from routers import course
from routers import student
from routers import regist
from routers import auth

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API jalan bro"}

Base.metadata.create_all(bind=engine)

app.include_router(mentor.router)
app.include_router(course.router)
app.include_router(student.router)
app.include_router(regist.router)
app.include_router(auth.router)