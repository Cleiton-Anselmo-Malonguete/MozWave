from abc import ABC,abstractmethod
from uuid import uuid4


class AbstractUserRepository(ABC):

    @abstractmethod
    def get_user_by_id(self,user_id:uuid4):
        raise NotImplementedError

    @abstractmethod
    def get_user_by_number(self,user_number):
        raise NotImplementedError

    @abstractmethod
    def save(self,user):
        raise NotImplementedError

    @abstractmethod
    def delete_user(self,user_id:uuid4):
        raise NotImplementedError
    
    @abstractmethod
    def update_user(self, user):
        raise NotImplementedError