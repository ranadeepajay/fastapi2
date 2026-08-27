from abc import ABC, abstractmethod

from models.review import Review


class ReviewRepository(ABC):

    @abstractmethod
    def create(
        self,
        review: Review
    ) -> Review:
        pass

    @abstractmethod
    def find_all(
        self
    ) -> list[Review]:
        pass

    @abstractmethod
    def find_by_id(
        self,
        review_id: int
    ) -> Review | None:
        pass

    @abstractmethod
    def find_by_product_id(
        self,
        product_id: int
    ) -> list[Review]:
        pass

    @abstractmethod
    def update(
        self,
        review: Review
    ) -> Review:
        pass

    @abstractmethod
    def delete(
        self,
        review: Review
    ) -> None:
        pass