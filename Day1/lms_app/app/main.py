from fastapi import FastAPI
from app.controllers import student_controller
from app.controllers import course_controller
from app.controllers import enrollment_controller
from app.middleware.cors import add_cors_middleware


app = FastAPI(title="LMS API")

add_cors_middleware(app)

app.include_router(student_controller.router)
app.include_router(course_controller.router)
app.include_router(enrollment_controller.router)