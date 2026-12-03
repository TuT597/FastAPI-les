from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter()

class Item(BaseModel):
    name: str
    price: float
    quantity: int
    category: str

products = {
    1: Item(name="T-shirt", price=19.99, quantity=25, category="shirts"),
    2: Item(name="Knitted Sweater", price=39.99, quantity=10, category="sweaters"),
    3: Item(name="Necklace", price=12.50, quantity=40, category="accessories"),
}

@router.get("/products")
def get_products():
    return products

@router.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")
    return products[product_id]

@router.post("/products", status_code=201)
def create_product(product: Item):
    new_id = max(products) + 1
    products[new_id] = product
    return {"id": new_id, "product": product}