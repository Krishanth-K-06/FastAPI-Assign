from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.product_service import LoanProductService
from app.schemas.product_schema import LoanProductCreate, LoanProductUpdate, LoanProductResponse

router = APIRouter(prefix="/loan-products", tags=["loan-products"])


@router.post("", response_model=LoanProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: LoanProductCreate, db: Session = Depends(get_db)):
    service = LoanProductService(db)
    return service.create_product(product)


@router.get("/{product_id}", response_model=LoanProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    service = LoanProductService(db)
    product = service.get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.get("", response_model=list[LoanProductResponse])
def list_products(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    service = LoanProductService(db)
    return service.list_products(skip, limit)


@router.put("/{product_id}", response_model=LoanProductResponse)
def update_product(product_id: int, product_update: LoanProductUpdate, db: Session = Depends(get_db)):
    service = LoanProductService(db)
    product = service.update_product(product_id, product_update)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    service = LoanProductService(db)
    success = service.delete_product(product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
