from interfaces.abstract_uow.abstract_order_uow import AbstractOrderUOW
from datalayer.sql.repositories.order_repository import OrderSQLRepository
from sqlalchemy.orm import Session

class OrderSQLUOW(AbstractOrderUOW):
    def __init__(self, session:Session):
        self.session = session

    def __enter__(self):
        self.order = OrderSQLRepository(session=self.session)
        return super().__enter__()

    def __exit__(self, exc_type, exc, tb):
        super().__exit__(exc_type, exc, tb)
        self.session.close()

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()