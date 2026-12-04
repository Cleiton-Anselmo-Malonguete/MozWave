from dataclasses import dataclass
from uuid import uuid4

from domain.entities import Product


@dataclass
class OrderItem:
    id:str
    product:Product
    qtd:int
