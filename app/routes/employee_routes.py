from fastapi import APIRouter
from app.models.employee_model import Employee
from app.controllers import employee_controller

router = APIRouter()

@router.post("/")
def create(employee: Employee):
    employee_controller.create_employee(employee)
    return {"message": "Employee created"}

@router.get("/")
def get_all():
    return employee_controller.get_employees()

@router.get("/{employee_id}")
def get_one(employee_id: str):
    return employee_controller.get_employee_by_id(employee_id)

@router.delete("/{employee_id}")
def delete(employee_id: str):
    employee_controller.delete_employee(employee_id)
    return {"message": "Employee deleted"}