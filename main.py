from fastapi import FastAPI
from app.routes import employee_routes, department_routes
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.include_router(department_routes.router, prefix="/departments", tags=["Departments"])
app.include_router(employee_routes.router, prefix="/employees", tags=["Employees"])
