from domain.entities.Product import Product
from domain.entities.User import User
from exceptions.product_exceptions import ProductNotFoundedError
from exceptions.user_exceptions import UserNotAuthorizedError
from interfaces.abstract_uow.abstract_product_uow import AbstractProductUOW
from uuid import uuid4
from datetime import datetime

def create_product(product_uow:AbstractProductUOW, user:User, name, price, brand, description, category, product_photo)->Product:
    if user.type != 'admin':
        raise UserNotAuthorizedError('Usuario nao autorizado')

    product = Product(
        id=str(uuid4()),
        name=name,
        price=price,
        brand=brand,
        description=description,
        category=category,
        product_photo=product_photo
    )

    with product_uow:
        product_uow.product.add_product(product=product)

    return product

def update_product_status(product_uow:AbstractProductUOW, user:User, product_id:str, status:str):
    with product_uow: 
        product = product_uow.product.get_product_by_id(product_id=product_id)
        if not product:
            raise ProductNotFoundedError('O produto nao foi encontrado')

        product.change_product_status(new_status=status)

        product_uow.product.update_product(product)
    return product


def update_product_price(product_uow:AbstractProductUOW, user:User, product_id:str, price):
    with product_uow: 
        product = product_uow.product.get_product_by_id(product_id=product_id)
        if not product:
            raise ProductNotFoundedError('O produto nao foi encontrado')

        product.change_price(price)

        product_uow.product.update_product(product)
    return product


def get_product(product_uow:AbstractProductUOW, user:User, product_id:str)->Product:
    with product_uow:
        product = product_uow.product.get_product_by_id(product_id=product_id)
        if not product:
            raise ProductNotFoundedError('O produto nao foi encontrado')

    return product

def search_product(product_uow:AbstractProductUOW, user:User, product_name:str)->Product:
    with product_uow:
        product = product_uow.product.get_product_by_name(product_name=product_name)
        if not product:
            return []

    return product



def get_products(product_uow:AbstractProductUOW, user:User)->list[Product]:
    with product_uow:
        products = product_uow.product.get_products(limit=200)
    return products


def get_products_to_feed(product_uow:AbstractProductUOW, user:User)->list[Product]:
    with product_uow:
        products = product_uow.product.get_products(limit=200)
        product_feed = []
        for product in products:
            if product.status == 'disponivel':
                product_feed.append(product)
        
    return product_feed






