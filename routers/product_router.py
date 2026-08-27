from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database.database import get_db
from schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse
)
from repositories.product_repository_impl import (
    ProductRepositoryImpl
)
from services.product_service import ProductService


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


def get_product_service(
    db: Session = Depends(get_db)
) -> ProductService:

    repository = ProductRepositoryImpl(db)

    return ProductService(repository)

@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    product_request: ProductCreate,
    service: ProductService = Depends(get_product_service)
):

    return service.create_product(product_request)

@router.get(
    "",
    response_model=list[ProductResponse]
)
def get_products(
    service: ProductService = Depends(get_product_service)
):

    return service.get_all_products()