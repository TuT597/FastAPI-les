from fastapi import FastAPI
from Products.product import router as products_router

app = FastAPI()
app.include_router(products_router)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
