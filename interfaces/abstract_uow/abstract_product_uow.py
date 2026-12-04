from abc import ABC, abstractmethod
from interfaces.abstract_repositories.abstract_product_repository import AbstractProductRepository

class AbstractProductUOW(ABC):
    product: AbstractProductRepository

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            self.commit()
        else:
            self.rollback()
    
    def __enter__(self):
        return self
    
    @abstractmethod
    def commit(self):
        raise NotImplementedError
    
    @abstractmethod
    def rollback(self):
        raise NotImplementedError