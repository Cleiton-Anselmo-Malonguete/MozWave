from abc import abstractmethod, ABC
from domain.entities.Product import Product

class AbstractProductRepository(ABC):

    @abstractmethod
    def add_product(self, product:Product):
        raise NotImplementedError
    
    @abstractmethod
    def get_products(self, limit:int)->list[Product]:
        raise NotImplementedError

    @abstractmethod
    def get_product_by_id(self, product_id:str)->Product:
        raise NotImplementedError

    @abstractmethod
    def get_product_by_name(self, product_name:str)->list[Product]:
        raise NotImplementedError

    @abstractmethod
    def update_product(self, product_id)->Product:
        raise NotImplementedError


    @abstractmethod
    def delete_product(self, product_id):
        raise NotImplementedError
        