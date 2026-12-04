from passlib.hash import pbkdf2_sha256
from interfaces.hash_interface import HashInterface

class Hash(HashInterface):
    
    def hash_password(self, password:str)->str:
        if password == ' ' or len(password)<8:
            return False
        return pbkdf2_sha256.hash(password)
    
    def verify_password(self, password, hash)->bool:
        if password == ' ' or not hash:
            return False
        return pbkdf2_sha256.verify(password, hash)