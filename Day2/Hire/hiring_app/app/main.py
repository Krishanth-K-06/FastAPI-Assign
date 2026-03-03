# Main application file
from fastapi import FastAPI
from app.controllers import user_controller, job_controller, application_controller

app = FastAPI()

app.include_router(user_controller.router)
app.include_router(job_controller.router)
app.include_router(application_controller.router)