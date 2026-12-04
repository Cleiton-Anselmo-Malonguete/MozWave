from interfaces.abstract_repositories.abstract_user_repository import AbstractUserRepository
from datalayer.sql.models.user_model import UserModel
from domain.entities.User import User
from sqlalchemy.orm import Session
from uuid import uuid4



class UserSQLRepository(AbstractUserRepository):
    def __init__(self, session:Session):
        self.session = session

    def get_user_by_id(self,user_id:uuid4):
        user_model = self.session.query(UserModel).filter_by(id = user_id).first()
        if user_model is None:
            return None
        return user_model.to_domain()

    def get_user_by_number(self,user_number):
        user_model = self.session.query(UserModel).filter_by(number = user_number).first()
        if user_model is None:
            return None
        return user_model.to_domain()

    def save(self,user):
        user_model = UserModel(
            id = user.id,
            name = user.name,
            number = user.number,
            password = user.password,
            created_at = user.created_at,
            type = user.type,
        )
        self.session.add(user_model)

    def delete_user(self,user_id:uuid4):
        user_model = self.session.query(UserModel).filter_by(id = user_id).first()
        self.session.delete(user_model)


    def update_user(self, user:User):
        user_model = self.session.query(UserModel).filter_by(id = user.id).first()
        user_model.number = user.number
        user_model.type = user.type
