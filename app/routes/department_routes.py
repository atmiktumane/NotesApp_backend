from fastapi import APIRouter
from app.models.department_model import Department
from app.controllers import department_controller

router = APIRouter()

@router.post("/")
def create(department: Department):
    department_controller.create_department(department)
    return {"message": "Department created"}

@router.get("/")
def get_all():
    return department_controller.get_departments()