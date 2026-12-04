from datetime import datetime

from domain.entities.Order import Order
from domain.entities.Product import Product
from domain.value_objects.OrderItem import OrderItem
from uuid import uuid4
import pytest


product = Product(id='123', name='carregador', price=750, brand="Samsung", description='250w', category='telemoveis', product_photo='http://shop.com/carregador')
product2 = Product(id='111', name='airpod', price=1000, brand="Apple", description='', category='telemoveis', product_photo='http://shop.com/airpod')
item = OrderItem(id=product.id, product= product, qtd=1)
item2 = OrderItem(id=product2.id, product=product2, qtd=5)

order = Order(id='ddddd', customer_id=uuid4(), customer_number=841076800, items=[], created_at=datetime.now())

def test_should_create_an_order():
    order = Order(id='ddddd', customer_id=uuid4(), customer_number=841076800, items=[], created_at=datetime.now())

    assert order.id == 'ddddd'

def test_should_raise_valueerror():

    with pytest.raises(ValueError):
        order.remove_item(item=item2)
        order.add_item(item=item)


def test_order_total():
    order.add_item(item=item)
    order.add_item(item=item2)

    assert order.total() == 5750.00
