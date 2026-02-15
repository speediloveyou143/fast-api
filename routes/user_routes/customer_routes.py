from fastapi import APIRouter


customer_router=APIRouter()

@customer_router.get("/customers")
async def customers():
    return {"message":"here is your'e all customers data"}

@customer_router.post("/create-customers")
async def create_customers():
    return {"message":"customer is created"}
