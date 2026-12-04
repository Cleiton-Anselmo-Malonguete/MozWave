from domain.value_objects.OrderItem import OrderItem
from domain.value_objects.Status import PendingStatus

class OrderDTO:
    def __init__(self, id, customer_id, customer_number, created_at, items, status, total):
        self.id = id
        self.customer_id = customer_id
        self.customer_number = customer_number
        self.created_at = created_at
        self.status = status
        self.total = total
        if items is None:
            self.items = []
        else:
            self.items = items[:]