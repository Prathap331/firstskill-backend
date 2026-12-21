from pydantic import BaseModel

class CreateOrderRequest(BaseModel):
    amount : int
    userId : str

class CreateOrderResponse(BaseModel):
    order_id: str
    amount: int
    currency: str
    status: str
