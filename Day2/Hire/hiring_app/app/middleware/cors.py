from fastapi.middleware.cors import CORSMiddleware

def setup_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],        # Allow all origins (homework simplicity)
        allow_methods=["*"],        # Allow all HTTP methods
        allow_headers=["*"],        # Allow all headers
        allow_credentials=True      # Allow cookies / auth headers
    )