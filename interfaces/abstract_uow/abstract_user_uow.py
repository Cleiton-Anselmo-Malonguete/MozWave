from abc import abstractmethod, ABC
from interfaces.abstract_repositories.abstract_user_repository import AbstractUserRepository

class AbstractUserUOW(ABC):
    user:AbstractUserRepository

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            self.commit()
        else:
            self.rollback()
    
    def __enter__(self):
        return self
    
    @abstractmethod
    def commit(self):
        raise NotImplementedError

    @abstractmethod
    def rollback(self):
        raise NotImplementedError