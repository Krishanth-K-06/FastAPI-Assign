from sqlalchemy.orm import Session
from app.repositories.product_repository import LoanProductRepository
from app.schemas.product_schema import LoanProductCreate, LoanProductUpdate, LoanProductResponse


class LoanProductService:
    def __init__(self, db: Session):
        self.repository = LoanProductRepository(db)

    def create_product(self, product: LoanProductCreate) -> LoanProductResponse:
        db_product = self.repository.create(product)
        return LoanProductResponse.model_validate(db_product)

    def get_product(self, product_id: int) -> LoanProductResponse | None:
        db_product = self.repository.get_by_id(product_id)
        if not db_product:
            return None
        return LoanProductResponse.model_validate(db_product)

    def list_products(self, skip: int = 0, limit: int = 10) -> list[LoanProductResponse]:
        products = self.repository.get_all(skip, limit)
        return [LoanProductResponse.model_validate(product) for product in products]

    def update_product(self, product_id: int, product_update: LoanProductUpdate) -> LoanProductResponse | None:
        db_product = self.repository.update(product_id, product_update)
        if not db_product:
            return None
        return LoanProductResponse.model_validate(db_product)

    def delete_product(self, product_id: int) -> bool:
        return self.repository.delete(product_id)
