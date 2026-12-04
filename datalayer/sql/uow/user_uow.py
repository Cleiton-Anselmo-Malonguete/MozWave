from interfaces.abstract_uow.abstract_user_uow import AbstractUserUOW
from sqlalchemy.orm import Session
from datalayer.sql.repositories.user_repository import UserSQLRepository


class UserSQLUOW(AbstractUserUOW):
    def __init__(self, session:Session):
        self.session = session

    def __enter__(self):
        self.user = UserSQLRepository(session=self.session)
        return super().__enter__()

    def __exit__(self, exc_type, exc, tb):
        super().__exit__(exc_type, exc, tb)
        self.session.close()

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()