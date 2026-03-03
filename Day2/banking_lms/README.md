# Banking Loan Management System

A FastAPI-based loan management system with PostgreSQL database.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment variables in `.env`:
```
DATABASE_URL=postgresql://username:password@localhost/banking_lms
SECRET_KEY=supersecretkey123
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

3. Run the application:
```bash
uvicorn app.main:app --reload
```

4. Access API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Users
- POST /users
- GET /users/{id}
- GET /users
- PUT /users/{id}
- DELETE /users/{id}

### Loan Products
- POST /loan-products
- GET /loan-products/{id}
- GET /loan-products
- PUT /loan-products/{id}
- DELETE /loan-products/{id}

### Loan Applications
- POST /loan-applications
- GET /loan-applications/{id}
- GET /loan-applications
- PUT /loan-applications/{id}/status

### Repayments
- POST /repayments
- GET /loan-applications/{id}/repayments
