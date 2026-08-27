from abc import ABC, abstractmethod

from models.product import Product


class ProductRepository(ABC):

    @abstractmethod
    def create(self, product: Product) -> Product:
        pass

    @abstractmethod
    def find_all(self) -> list[Product]:
        pass

    @abstractmethod
    def find_by_id(self, product_id: int) -> Product | None:
        pass

    @abstractmethod
    def update(self, product: Product) -> Product:
        pass

    @abstractmethod
    def delete(self, product: Product) -> None:
        pass