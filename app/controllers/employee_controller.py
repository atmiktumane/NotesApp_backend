from app.config.database import db
from app.models.employee_model import Employee

employee_collection = db["employees"]
department_collection = db["departments"]

def create_employee(emp: Employee):
    employee_collection.insert_one(emp.dict())

def get_employees():
    employees = []
    for emp in employee_collection.find({}, {"_id": 0}):
        dept = department_collection.find_one({"department_id": emp["department_id"]}, {"_id": 0})
        emp["department"] = dept
        employees.append(emp)
    return employees

def get_employee_by_id(employee_id: str):
    emp = employee_collection.find_one({"employee_id": employee_id}, {"_id": 0})
    if emp:
        dept = department_collection.find_one({"department_id": emp["department_id"]}, {"_id": 0})
        emp["department"] = dept
    return emp

def delete_employee(employee_id: str):
    employee_collection.delete_one({"employee_id": employee_id})