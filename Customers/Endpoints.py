from fastapi import APIRouter
from Customers.Data import customers
from Customers.Model import Customer

router = APIRouter()

# Alle customers ophalen
@router.get("/")
def get_customers():
    return customers

@router.get("/{id}")
def get_customer_by_id(id: int):
    return customers[id]

@router.post("/create")
def create_customer(customer: Customer):
    customers[customer.id] = customer
    return customer


