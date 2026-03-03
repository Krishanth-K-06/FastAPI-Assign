from fastapi import FastAPI
from app.core.database import Base, engine
from app.middleware.cors import add_cors_middleware
from app.middleware.logging_middleware import logging_middleware
from app.exceptions.custom_exceptions import (
    UserNotFoundException,
    ProductNotFoundException,
    ApplicationNotFoundException,
    UnauthorizedException
)
from app.exceptions.exception_handlers import (
    user_not_found_handler,
    product_not_found_handler,
    application_not_found_handler,
    unauthorized_handler
)
from app.controllers.user_controller import router as user_router
from app.controllers.product_controller import router as product_router
from app.controllers.application_controller import router as application_router
from app.controllers.repayment_controller import router as repayment_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Banking Loan Management System", version="1.0.0")

add_cors_middleware(app)
app.middleware("http")(logging_middleware)

app.add_exception_handler(UserNotFoundException, user_not_found_handler)
app.add_exception_handler(ProductNotFoundException, product_not_found_handler)
app.add_exception_handler(ApplicationNotFoundException, application_not_found_handler)
app.add_exception_handler(UnauthorizedException, unauthorized_handler)

app.include_router(user_router)
app.include_router(product_router)
app.include_router(application_router)
app.include_router(repayment_router)


@app.get("/")
def root():
    return {"message": "Banking Loan Management System API"}


@app.get("/health")
def health():
    return {"status": "healthy"}
