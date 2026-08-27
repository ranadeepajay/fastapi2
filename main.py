from fastapi import FastAPI

from database.database import Base, engine
from exceptions.handlers import product_not_found_handler
from exceptions.product_exceptions import ProductNotFoundException
from routers.product_router import router as product_router

# Import models so SQLAlchemy knows about them
from models.product import Product


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Product API"
)


app.add_exception_handler(
    ProductNotFoundException,
    product_not_found_handler
)


app.include_router(product_router)