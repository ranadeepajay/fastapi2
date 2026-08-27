from models.product import Product
from schemas.product import ProductCreate, ProductUpdate
from repositories.product_repository import ProductRepository
from exceptions.product_exceptions import ProductNotFoundException


class ProductService:

    def __init__(
        self,
        repository: ProductRepository
    ):
        self.repository = repository

    def create_product(
        self,
        product_request: ProductCreate
    ) -> Product:

        product = Product(
            name=product_request.name,
            description=product_request.description,
            price=product_request.price,
            quantity=product_request.quantity
        )

        return self.repository.create(product)

    def get_all_products(self) -> list[Product]:

        return self.repository.find_all()

    def get_product_by_id(
        self,
        product_id: int
    ) -> Product:

        product = self.repository.find_by_id(product_id)

        if product is None:
            raise ProductNotFoundException(product_id)

        return product

    def update_product(
        self,
        product_id: int,
        product_request: ProductUpdate
    ) -> Product:

        product = self.repository.find_by_id(product_id)

        if product is None:
            raise ProductNotFoundException(product_id)

        update_data = product_request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(product, field, value)

        return self.repository.update(product)

    def delete_product(
        self,
        product_id: int
    ) -> None:

        product = self.repository.find_by_id(product_id)

        if product is None:
            raise ProductNotFoundException(product_id)

        self.repository.delete(product)