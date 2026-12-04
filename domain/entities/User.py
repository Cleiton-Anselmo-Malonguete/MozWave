

from datetime import datetime


class User:
    def __init__(
            self, name:str, number:str, password:str, id:str, created_at:datetime, type:str = 'normal', 
            ):
        self.id = id 
        self.name = name
        self.number = number
        self.__password = password
        self.created_at = created_at
        self.type = type


    @property
    def password(self):
        return self.__password

    def change_password(self,password:str):
        self.__password = password


    def change_number(self,number:str)->bool:
        if not self.is_valid_number(number=number):
            return False
        self.number = number
        return True

    def change_type(self,type:str, other:User)->bool:
        if not self.can_change_type(type=type, other=other):
            return False
        self.type = type
        return True

    
    def can_change_type(self, type:str, other:User):
        if other.type != 'admin' or not type in ['normal', 'admin']:
            return False
        return True
    
    def is_valid_number(self, number:str):
        if len(number)<9 or len(number)>9:
            return False
        elif number[:2] not in ['82','83','84','85','86','87']:
            return False
        return True
