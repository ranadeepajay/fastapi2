from sqlalchemy.orm import Session

from models.review import Review
from repositories.review_repository import ReviewRepository


class ReviewRepositoryImpl(ReviewRepository):

    def __init__(
        self,
        db: Session
    ):
        self.db = db

    def create(
        self,
        review: Review
    ) -> Review:

        self.db.add(review)

        self.db.commit()

        self.db.refresh(review)

        return review

    def find_all(
        self
    ) -> list[Review]:

        return (
            self.db
            .query(Review)
            .all()
        )

    def find_by_id(
        self,
        review_id: int
    ) -> Review | None:

        return (
            self.db
            .query(Review)
            .filter(
                Review.review_id == review_id
            )
            .first()
        )

    def find_by_product_id(
        self,
        product_id: int
    ) -> list[Review]:

        return (
            self.db
            .query(Review)
            .filter(
                Review.product_id == product_id
            )
            .all()
        )

    def update(
        self,
        review: Review
    ) -> Review:

        self.db.commit()

        self.db.refresh(review)

        return review

    def delete(
        self,
        review: Review
    ) -> None:

        self.db.delete(review)

        self.db.commit()