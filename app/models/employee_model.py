from pydantic import BaseModel

class Employee(BaseModel):
    employee_id: str
    employee_name: str
    address: str
    department_id: str