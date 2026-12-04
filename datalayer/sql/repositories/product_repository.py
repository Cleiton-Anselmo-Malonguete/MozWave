from interfaces.abstract_repositories.abstract_product_repository import AbstractProductRepository
from datalayer.sql.models.product_model import ProductModel
from sqlalchemy.orm import Session
from domain.entities.Product import Product

class ProductSQLRepository(AbstractProductRepository):
    def __init__(self, session:Session):
        self.session = session

    def add_product(self, product:Product):
        product_model = ProductModel(
            id=product.id,
            name=product.name,
            price=product.price,
            brand=product.brand,
            description=product.description,
            category=product.category,
            product_photo=product.product_photo,
            status = product.status
        )
        self.session.add(product_model)

    def get_products(self, limit:int)->list[Product]:
        products_model = self.session.query(ProductModel).limit(limit=limit).all()
        products = [product.to_domain() for product in products_model]
        return products


    def get_product_by_id(self, product_id:str)->Product:
        product_model = self.session.query(ProductModel).filter_by(id=product_id).first()
        if product_model is None:
            return None
        return product_model.to_domain()

    def get_product_by_name(self, product_name:str)->list[Product]:
        product_model = self.session.query(ProductModel).filter(ProductModel.name.ilike(f"%{product_name}%")).all()
        if len(product_model)<1:
            return None
        return [product.to_domain() for product in product_model]

    def update_product(self, product:Product)->Product:
        product_model = self.session.query(ProductModel).filter_by(id=product.id).first()
        product_model.price = product.price
        product_model.status = product.status


    def delete_product(self, product_id):
        product_model = self.session.query(ProductModel).filter_by(id=product_id).first()
        self.session.delete(product_model)
        