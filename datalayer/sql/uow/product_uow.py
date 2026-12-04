from interfaces.abstract_uow.abstract_product_uow import AbstractProductUOW
from datalayer.sql.repositories.product_repository import ProductSQLRepository
from sqlalchemy.orm import Session

class ProductSQLUOW(AbstractProductUOW):
    def __init__(self, session:Session):
        self.session = session

    def __enter__(self):
        self.product = ProductSQLRepository(session=self.session)
        return super().__enter__()

    def __exit__(self, exc_type, exc, tb):
        super().__exit__(exc_type, exc, tb)
        self.session.close()

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()
        