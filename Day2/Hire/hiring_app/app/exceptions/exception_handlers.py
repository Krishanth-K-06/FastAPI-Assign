# Exception handlers
# app/exceptions/exception_handlers.py

from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import (
    UserNotFoundException,
    DuplicateUserException,
    JobNotFoundException,
    UnauthorizedActionException,
    DuplicateApplicationException
)


def register_exception_handlers(app):

    @app.exception_handler(UserNotFoundException)
    async def user_not_found_handler(request: Request, exc: UserNotFoundException):
        return JSONResponse(
            status_code=404,
            content={"detail": "User not found"}
        )

    @app.exception_handler(DuplicateUserException)
    async def duplicate_user_handler(request: Request, exc: DuplicateUserException):
        return JSONResponse(
            status_code=400,
            content={"detail": "User already exists"}
        )

    @app.exception_handler(JobNotFoundException)
    async def job_not_found_handler(request: Request, exc: JobNotFoundException):
        return JSONResponse(
            status_code=404,
            content={"detail": "Job not found"}
        )

    @app.exception_handler(UnauthorizedActionException)
    async def unauthorized_handler(request: Request, exc: UnauthorizedActionException):
        return JSONResponse(
            status_code=403,
            content={"detail": "Unauthorized action"}
        )

    @app.exception_handler(DuplicateApplicationException)
    async def duplicate_application_handler(request: Request, exc: DuplicateApplicationException):
        return JSONResponse(
            status_code=400,
            content={"detail": "Application already exists"}
        )