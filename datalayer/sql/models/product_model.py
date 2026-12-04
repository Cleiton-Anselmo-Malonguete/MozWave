from datalayer.sql.base import Base
from sqlalchemy import String,Integer,Column
from domain.entities.Product import Product
from sqlalchemy.orm import relationship


class ProductModel(Base):
    __tablename__ = 'products'

    id = Column(String, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Integer, nullable= False)
    brand = Column(String(100), nullable=False)
    description = Column(String(100), nullable=False)
    category = Column(String(100), nullable=False)
    product_photo = Column(String , nullable=False)
    status = Column(String, nullable=False)

    items = relationship('OrderItemModel', back_populates='product')

    def to_domain(self):
        return Product(
            id=self.id,
            name=self.name,
            price=self.price,
            brand=self.brand,
            description=self.description,
            category=self.category,
            product_photo=self.product_photo,
            status = self.status
        )