from domain.entities.User import User
from exceptions.order_exceptions import OrderNotFoundedError
from exceptions.user_exceptions import UserNotAuthorizedError
from interfaces.abstract_uow.abstract_order_uow import AbstractOrderUOW
from interfaces.abstract_uow.abstract_product_uow import AbstractProductUOW
from domain.value_objects.OrderItem import OrderItem
from domain.entities.Order import Order
from uuid import uuid4
from datetime import datetime
from infrastructure.DTO.order_dto import OrderDTO



def create_order(order_uow:AbstractOrderUOW, customer_id:str, customer_number:str, items:list ):
    order = Order(
        id = str(uuid4()),
        customer_id=customer_id,
        customer_number=customer_number,
        created_at= datetime.now(),
        items=items
    )
    with order_uow:
        order_uow.order.add_order(order=order)
    return order

def get_order_items(product_uow:AbstractProductUOW, order:Order)->Order:
    items = []
    with product_uow:
        for index, item in enumerate(order.items):
            product = product_uow.product.get_product_by_id(item.product_id)
            items.append(
                OrderItem(
                    id=product.id,
                    product=product,
                    qtd=item.qtd
                )
            )
    return items
            

def get_order(order_uow:AbstractOrderUOW, product_uow:AbstractProductUOW, order_id:str)->dict:
    with order_uow:
        order = order_uow.order.get_order(order_id=order_id)
        if not order:
            raise OrderNotFoundedError('O pedido nao foi achado')
        
        order.items = get_order_items(product_uow=product_uow, order=order)
        order_res = OrderDTO(
            id=order.id,
            customer_id=order.customer_id,
            created_at=order.created_at,
            customer_number=order.customer_number,
            items=order.items,
            status=order.status,
            total=order.total()
        )
    return order_res



def get_user_orders(order_uow:AbstractOrderUOW, product_uow:AbstractProductUOW, user_id:str):
    res = []
    with order_uow:
        orders = order_uow.order.get_order_by_customer_id(customer_id=user_id)
        if len(orders)<1:
            return res
        
        for order in orders:
            order.items = get_order_items(product_uow=product_uow, order=order)
            order_res = OrderDTO(
                id=order.id,
                customer_id=order.customer_id,
                customer_number=order.customer_number,
                created_at=order.created_at,
                items=order.items,
                status=order.status,
                total=order.total()
            )

            res.append(order_res)
    return res



def update_order_status(order_uow:AbstractOrderUOW, order_id:str, user:User, status:str):
    if user.type != 'admin':
        raise UserNotAuthorizedError('Usuario nao autorizado')
    
    with order_uow:
        order = order_uow.order.get_order(order_id=order_id)
        if not order:
            raise OrderNotFoundedError('O pedido nao foi achado')
        
        if status == 'PRONTO':
            order.ready()
        elif status == "ENTREGUE":
            order.deliver()
        elif status == 'CANCELADO':
            order.cancel()

        order_uow.order.update_order(order)

    return order

def cancel_order(order_uow:AbstractOrderUOW, order_id:str):
    with order_uow:
        order = order_uow.order.get_order(order_id=order_id)
        if not order:
            raise OrderNotFoundedError('O pedido nao foi achado')
        order.cancel()
        order_uow.order.update_order(order)
    return order

def get_orders(order_uow:AbstractOrderUOW, product_uow:AbstractProductUOW, user:User)->list[Order]:
    if user.type != 'admin':
        raise UserNotAuthorizedError('Usuario nao autorizado')

    res = []
    with order_uow:
        orders = order_uow.order.get_orders()
        if len(orders)<1:
            return res
        
        for order in orders:
            order.items = get_order_items(product_uow=product_uow, order=order)
            order_res = OrderDTO(
                id=order.id,
                customer_id=order.customer_id,
                customer_number=order.customer_number,
                created_at=order.created_at,
                items=order.items,
                status=order.status,
                total=order.total()
            )

            res.append(order_res)
    return res