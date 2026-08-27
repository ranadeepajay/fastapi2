from fastapi import Request
from fastapi.responses import JSONResponse

from exceptions.product_exceptions import (
    ProductNotFoundException
)

from exceptions.review_exceptions import (
    ReviewNotFoundException,
    ProductNotFoundForReviewException
)


def product_not_found_handler(
    request: Request,
    exc: ProductNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": str(exc)
        }
    )


def review_not_found_handler(
    request: Request,
    exc: ReviewNotFoundException
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": str(exc)
        }
    )


def product_not_found_for_review_handler(
    request: Request,
    exc: ProductNotFoundForReviewException
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": str(exc)
        }
    )