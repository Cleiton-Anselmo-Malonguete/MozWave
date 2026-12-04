from datalayer.sql.base import Base
from sqlalchemy import String,Integer,Column , ForeignKey
from domain.value_objects.OrderItem import OrderItem
from sqlalchemy.orm import relationship

class OrderItemModel(Base):
    __tablename__ = 'items'
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(String, ForeignKey('products.id'))
    order_id = Column(String, ForeignKey('orders.id'))
    qtd = Column(Integer, nullable=False)

    product = relationship('ProductModel', back_populates='items')

    