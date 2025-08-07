from app.config.database import db
from app.models.department_model import Department

department_collection = db["departments"]

def create_department(dept: Department):
    department_collection.insert_one(dept.dict())

def get_departments():
    return list(department_collection.find({}, {"_id": 0}))