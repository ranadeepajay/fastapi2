class ProductNotFoundException(Exception):

    def __init__(self, product_id: int):
        self.product_id = product_id
        self.message = f"Product with id {product_id} not found"

        super().__init__(self.message)