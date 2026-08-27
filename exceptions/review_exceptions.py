class ReviewNotFoundException(Exception):

    def __init__(
        self,
        review_id: int
    ):
        self.review_id = review_id

        super().__init__(
            f"Review with id {review_id} not found"
        )
class ProductNotFoundForReviewException(Exception):

    def __init__(
        self,
        product_id: int
    ):
        self.product_id = product_id

        super().__init__(
            f"Product with id {product_id} not found"
        )