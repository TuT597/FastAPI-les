from pydantic import BaseModel, Field

class Product(BaseModel):
    product_id: int
    name: str
    price: float

class OrderItem(BaseModel):
    product_id: int
    quantity: int
    unit_price: float

class Order(BaseModel):
    order_id: int
    customer_id: int
    items: list[OrderItem] = Field(min_length=1)