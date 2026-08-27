from fastapi import Request
from fastapi.responses import JSONResponse

from exceptions.product_exceptions import ProductNotFoundException


async def product_not_found_handler(
    request: Request,
    exc: ProductNotFoundException
):

    return JSONResponse(
        status_code=404,
        content={
            "error": "PRODUCT_NOT_FOUND",
            "message": exc.message
        }
    )