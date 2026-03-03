from fastapi import FastAPI
#from middleware.cors import add_cors_middleware
from controllers import loan_controller
app = FastAPI()

#add_cors_middleware(app)

app.include_router(loan_controller.router)  