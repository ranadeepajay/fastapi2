from sqlalchemy.orm import Session

from models.product import Product
from repositories.product_repository import ProductRepository


class ProductRepositoryImpl(ProductRepository):

    def __init__(self, db: Session):
        self.db = db

    def create(self, product: Product) -> Product:

        self.db.add(product)

        self.db.commit()

        self.db.refresh(product)

        return product

    def find_all(self) -> list[Product]:

        return self.db.query(Product).all()

    def find_by_id(
        self,
        product_id: int
    ) -> Product | None:

        return (
            self.db
            .query(Product)
            .filter(Product.product_id == product_id)
            .first()
        )

    def update(self, product: Product) -> Product:

        self.db.commit()

        self.db.refresh(product)

        return product

    def delete(self, product: Product) -> None:

        self.db.delete(product)

        self.db.commit()