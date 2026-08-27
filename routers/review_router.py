from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database.database import get_db

from schemas.review import (
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse
)

from repositories.review_repository_impl import (
    ReviewRepositoryImpl
)

from repositories.product_repository_impl import (
    ProductRepositoryImpl
)

from services.review_service import ReviewService


router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)


def get_review_service(
    db: Session = Depends(get_db)
) -> ReviewService:

    review_repository = ReviewRepositoryImpl(db)

    product_repository = ProductRepositoryImpl(db)

    return ReviewService(
        review_repository,
        product_repository
    )


@router.post(
    "",
    response_model=ReviewResponse,
    status_code=status.HTTP_201_CREATED
)
def create_review(
    review_request: ReviewCreate,
    service: ReviewService = Depends(
        get_review_service
    )
):
    return service.create_review(
        review_request
    )


@router.get(
    "",
    response_model=list[ReviewResponse]
)
def get_reviews(
    service: ReviewService = Depends(
        get_review_service
    )
):
    return service.get_all_reviews()


@router.get(
    "/{review_id}",
    response_model=ReviewResponse,
    status_code=status.HTTP_200_OK
)
def get_review(
    review_id: int,
    service: ReviewService = Depends(
        get_review_service
    )
):
    return service.get_review_by_id(
        review_id
    )


@router.get(
    "/product/{product_id}",
    response_model=list[ReviewResponse],
    status_code=status.HTTP_200_OK
)
def get_product_reviews(
    product_id: int,
    service: ReviewService = Depends(
        get_review_service
    )
):
    return service.get_reviews_by_product_id(
        product_id
    )


@router.put(
    "/{review_id}",
    response_model=ReviewResponse,
    status_code=status.HTTP_200_OK
)
def update_review(
    review_id: int,
    review_request: ReviewUpdate,
    service: ReviewService = Depends(
        get_review_service
    )
):
    return service.update_review(
        review_id,
        review_request
    )


@router.delete(
    "/{review_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_review(
    review_id: int,
    service: ReviewService = Depends(
        get_review_service
    )
):
    service.delete_review(
        review_id
    )