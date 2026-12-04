from abc import abstractmethod, ABC
from domain.entities.Order import Order

class AbstractOrderRepository(ABC):

    @abstractmethod
    def add_order(self, order:Order)->Order:
        raise NotImplementedError

    @abstractmethod
    def get_order(self, order_id:str)->Order:
        raise NotImplementedError

    @abstractmethod
    def get_orders(self)->list[Order]:
        raise NotImplementedError


    @abstractmethod
    def get_order_by_customer_id(self, customer_id:str)->list[Order]:
        raise NotImplementedError
    
    @abstractmethod
    def update_order(self, order_id:str)->Order:
        raise NotImplementedError

    @abstractmethod
    def delete_order(self, order_id:str):
        raise NotImplementedError