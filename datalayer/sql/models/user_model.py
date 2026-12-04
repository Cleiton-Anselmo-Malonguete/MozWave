from datalayer.sql.base import Base
from sqlalchemy import String,Integer,Column,DateTime, ForeignKey
from domain.entities.User import User

class UserModel(Base):
    __tablename__='users'
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    number = Column(String, nullable=False,unique=True)
    password = Column(String, nullable=False)
    created_at = Column(DateTime,nullable=False)
    type = Column(String, nullable=False)

    def to_domain(self)->User:
        return User(
            name=self.name,
            number=self.number,
            password=self.password,
            id=self.id,
            created_at=self.created_at,
            type=self.type
        )
