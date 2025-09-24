from fastapi import FastAPI
from .routers import auth, exams, courses, grading, dashboard

app = FastAPI()
app.include_router(auth.router)
app.include_router(exams.router)
app.include_router(courses.router)
app.include_router(grading.router)
app.include_router(dashboard.router)
