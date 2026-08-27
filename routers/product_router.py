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


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK
)
def get_product(
    product_id: int,
    service: ProductService = Depends(get_product_service)
):
    return service.get_product_by_id(product_id)


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    status_code=status.HTTP_200_OK
)
def update_product(
    product_id: int,
    product_request: ProductUpdate,
    service: ProductService = Depends(get_product_service)
):
    return service.update_product(
        product_id,
        product_request
    )


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_product(
    product_id: int,
    service: ProductService = Depends(get_product_service)
):
    service.delete_product(product_id)