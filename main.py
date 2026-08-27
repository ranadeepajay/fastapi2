from fastapi import FastAPI

from database.database import Base, engine

from exceptions.handlers import (
    product_not_found_handler,
    review_not_found_handler,
    product_not_found_for_review_handler
)

from exceptions.product_exceptions import (
    ProductNotFoundException
)

from exceptions.review_exceptions import (
    ReviewNotFoundException,
    ProductNotFoundForReviewException
)

from routers.product_router import (
    router as product_router
)

from routers.review_router import (
    router as review_router
)

# Import models so SQLAlchemy knows about them
from models.product import Product
from models.review import Review


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="Product API"
)


app.add_exception_handler(
    ProductNotFoundException,
    product_not_found_handler
)

app.add_exception_handler(
    ReviewNotFoundException,
    review_not_found_handler
)

app.add_exception_handler(
    ProductNotFoundForReviewException,
    product_not_found_for_review_handler
)


app.include_router(
    product_router
)

app.include_router(
    review_router
)