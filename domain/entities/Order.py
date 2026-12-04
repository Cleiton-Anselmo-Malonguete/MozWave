from domain.value_objects.OrderItem import OrderItem
from domain.value_objects.Status import PendingStatus

class Order:
    def __init__(self, id, customer_id, customer_number, created_at, items:list = None, status = PendingStatus()):
        self.id = id
        self.customer_id = customer_id
        self.customer_number = customer_number
        self.created_at = created_at
        self.__status = status
        if items is None:
            self.items = []
        else:
            self.items = items[:]

    @property
    def status(self):
        return self.__status.value

    def add_item(self, item:OrderItem):
        if item in self.items:
            raise ValueError('O item ja foi adicionado ao pedido')
        self.items.append(item)

    def remove_item(self, item:OrderItem):
        if item not in self.items:
            raise ValueError('O item nao esta no pedido')
        self.items.remove(item)

    def total(self)->float:
        total = sum([item.product.price * item.qtd for item in self.items])
        return total

    def set_state(self, new_status):
        self.__status = new_status

    def ready(self):
        self.__status.ready(self)

    def cancel(self):
        self.__status.cancel(self)

    def deliver(self):
        self.__status.deliver(self)

    def __gt__(self, other):
        return self.created_at > other.created_at

        