from fastapi import FastAPI
from Customers.Endpoints import router as customers_router
from orders.endpoints import router as orders_router

app = FastAPI()
app.include_router(products_router)

app.include_router(orders_router, prefix="/orders")
app.include_router(customers_router, prefix="/customers")


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
