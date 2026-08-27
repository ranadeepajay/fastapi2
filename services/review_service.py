from models.review import Review
from schemas.review import ReviewCreate, ReviewUpdate

from repositories.review_repository import ReviewRepository
from repositories.product_repository import ProductRepository

from exceptions.review_exceptions import (
    ReviewNotFoundException,
    ProductNotFoundForReviewException
)


class ReviewService:

    def __init__(
        self,
        review_repository: ReviewRepository,
        product_repository: ProductRepository
    ):
        self.review_repository = review_repository
        self.product_repository = product_repository

    def create_review(
        self,
        review_request: ReviewCreate
    ) -> Review:

        product = self.product_repository.find_by_id(
            review_request.product_id
        )

        if product is None:
            raise ProductNotFoundForReviewException(
                review_request.product_id
            )

        review = Review(
            rating=review_request.rating,
            comment=review_request.comment,
            product_id=review_request.product_id
        )

        return self.review_repository.create(review)

    def get_all_reviews(
        self
    ) -> list[Review]:

        return self.review_repository.find_all()

    def get_review_by_id(
        self,
        review_id: int
    ) -> Review:

        review = self.review_repository.find_by_id(
            review_id
        )

        if review is None:
            raise ReviewNotFoundException(review_id)

        return review

    def get_reviews_by_product_id(
        self,
        product_id: int
    ) -> list[Review]:

        product = self.product_repository.find_by_id(
            product_id
        )

        if product is None:
            raise ProductNotFoundForReviewException(
                product_id
            )

        return self.review_repository.find_by_product_id(
            product_id
        )

    def update_review(
        self,
        review_id: int,
        review_request: ReviewUpdate
    ) -> Review:

        review = self.review_repository.find_by_id(
            review_id
        )

        if review is None:
            raise ReviewNotFoundException(review_id)

        update_data = review_request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(review, field, value)

        return self.review_repository.update(review)

    def delete_review(
        self,
        review_id: int
    ) -> None:

        review = self.review_repository.find_by_id(
            review_id
        )

        if review is None:
            raise ReviewNotFoundException(review_id)

        self.review_repository.delete(review)