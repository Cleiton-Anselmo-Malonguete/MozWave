from abc import ABC, abstractmethod

class HashInterface(ABC):
    @abstractmethod
    def hash_password(self, password:str)->str:
        pass

    @abstractmethod
    def verify_password(self, password, hash)->bool:
        pass