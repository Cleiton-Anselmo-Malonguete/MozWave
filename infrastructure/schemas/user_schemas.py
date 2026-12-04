from pydantic import BaseModel
from datetime import datetime

class CreateUserSchema(BaseModel):
    name:str
    number:str
    password:str

    class Config:
        from_attributes = True

class UserResponseSchema(BaseModel):
    name:str
    number:str
    type:str
    created_at:datetime

    class Config:
        from_attributes = True

class LoginSchema(BaseModel):
    number:str
    password:str

    class Config:
        from_attributes = True

class ResponseSchemaProfile(BaseModel):
    id:str
    name:str
    number:str
    created_at:datetime
    type:str
    
    class Config:
        from_attributes = True


class UpdatePasswordSchema(BaseModel):
    password:str

    class Config:
        from_attributes = True

class UpdateNumberSchema(BaseModel):
    number:str

    class Config:
        from_attributes = True


class UpdateTypeSchema(BaseModel):
    user_id:str
    type:str

    class Config:
        from_attributes = True
