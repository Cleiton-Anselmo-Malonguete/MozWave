from pydantic import BaseModel

class CreateOrderSchema(BaseModel):
    customer_number:str
    items:list

    class Config:
        from_attributes = True


class UpdateOrderStatusSchema(BaseModel):
    order_id:str
    status:str

    class Config:
        from_attributes = True

class CancelOrderSchema(BaseModel):
    order_id:str

    class Config:
        from_attributes = True
        

class GetOrderSchema(BaseModel):
    order_id:str

    class Config:
        from_attributes = True  