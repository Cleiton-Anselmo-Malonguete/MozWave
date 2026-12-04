from pydantic import BaseModel
from datetime import datetime

class CreateProductSchema(BaseModel):
    name:str
    price:str
    brand:str
    description:str
    category:str
    product_photo:str

    class Config:
        from_attributes = True


class UpdateProductStatusSchema(BaseModel):
    product_id:str
    status:str

    class Config:
        from_attributes = True

class UpdateProductPriceSchema(BaseModel):
    product_id:str
    price:str

    class Config:
        from_attributes = True


class GetProductSchema(BaseModel):
    product_id:str

    class Config:
        from_attributes = True

class SearchProductSchema(BaseModel):
    product_name:str

    class Config:
        from_attributes = True