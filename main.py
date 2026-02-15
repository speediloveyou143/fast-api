from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from plugins.mongo_connection.mongo_connect import connect_to_mongoDB
# -------------imports from  models--------------
from models.user_models.customer_model import Employee
# -------------imports from  routes--------------
from routes.user_routes.customer_routes import customer_router
app=FastAPI()
connect_to_mongoDB()

# 100apis

@app.get('/')
async def home():
    return {"message":"this is home route your'e backend is working"}


# pydantic schema
class FamilySchema(BaseModel):
    father:str
    mother:str
    siblings:List[str]
    
class AddressSchema(BaseModel):
    country:str
    state:str
    pincode:int
    family_details:FamilySchema
    
class SalaryDetailsSchema(BaseModel):
    salary:int
    increment:int
    bonus:int

class EmployeeSchema(BaseModel):
    name:str
    email:str
    mobile_num:str
    address:AddressSchema
    skills:List[str]
    salary_details:SalaryDetailsSchema
    marriage:bool
    
@app.post('/employee')
async def employee(employee:EmployeeSchema):
    print(employee)
    family_details={
        "father":employee.address.family_details.father,
        "mother":employee.address.family_details.mother,
        "siblings":employee.address.family_details.siblings
    }
    address={
        "country":employee.address.country,
        "state":employee.address.state,
        "pincode":employee.address.pincode,
        "family_details":family_details
    }
    salary_det={
        "salary":employee.salary_details.salary,
        "increment":employee.salary_details.increment,
        "bonus":employee.salary_details.bonus
    }
    new_user=Employee(
        name=employee.name,
        email=employee.email,
        mobile_num=employee.mobile_num,
        address=address,
        skills=employee.skills,
        salary_details=salary_det,
        marriage=employee.marriage
    )
    
    new_user.save()
    return {"message":"this is home route your'e backend is working","employee":employee}

# ---------Integrate routes----------
app.include_router(customer_router)
