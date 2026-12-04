from domain.entities.Product import Product
import pytest

from exceptions.product_exceptions import InvalidPriceError


product = Product(id='123', name='carregador', price=750.00, brand="Samsung", description='250w', category='telemoveis', product_photo='http://shop.com/carregador')

def test_create_product():
    product.id == '123'
    product.name == 'carregador'
    product.price == 750.00
    product.brand == 'Samsung'

def test_change_price():
    product.change_price(650.00)
    product.price == 650.00

def test_should_raise_invalidpriceerror():
    with pytest.raises(InvalidPriceError):
        product.change_price(-1)
        product.change_price(0)