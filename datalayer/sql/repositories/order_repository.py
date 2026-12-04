from interfaces.abstract_repositories.abstract_order_repository import AbstractOrderRepository
from sqlalchemy.orm import Session
from domain.entities.Order import Order
from domain.value_objects.OrderItem import OrderItem
from datalayer.sql.models.order_item_model import OrderItemModel
from datalayer.sql.models.order_model import OrderModel
from sqlalchemy.orm import joinedload

class OrderSQLRepository(AbstractOrderRepository):
    def __init__(self, session:Session):
        self.session = session

    def add_order(self, order:Order)->Order:
        order_model = OrderModel(
            id=order.id,
            customer_id=order.customer_id,
            customer_number=order.customer_number,
            created_at=order.created_at,
            status = order.status
        )

        self.session.add(order_model)
        self.add_order_items(order.id, order.items)

    def add_order_items(self, order_id, order_items:list):
        for order_item in order_items:
            order_item_model = OrderItemModel(
                product_id=order_item["product_id"],
                order_id = order_id,
                qtd = order_item["qtd"]
            )
            self.session.add(order_item_model)


    def get_order(self, order_id:str)->Order:
        order_model = self.session.query(OrderModel).filter_by(id = order_id).first()
        if order_model is None:
            return None
        return order_model.to_domain()


    def get_orders(self)->list[Order]:
        orders_model = self.session.query(OrderModel).all()
        if len(orders_model) < 0:
            return []
        return [order_model.to_domain() for order_model in orders_model]


    def get_order_by_customer_id(self, customer_id:str)->list[Order]:
        order_model = self.session.query(OrderModel).filter_by(customer_id=customer_id).all()
        orders = [order.to_domain() for order in order_model]
        return orders
    
    def update_order(self, order:Order)->Order:
        order_model = self.session.query(OrderModel).filter_by(id = order.id).first()
        order_model.status = order.status

    def delete_order(self, order_id:str):
        raise NotImplementedError
    