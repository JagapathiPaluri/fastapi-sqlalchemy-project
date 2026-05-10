from sqlalchemy.orm import Session
from fastapi import HTTPException
import models, schemas

def get_employee(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()      

def create_employee(db: Session, employee: schemas.EmployeeCreate):

    existing_employee = db.query(models.Employee).filter(
        models.Employee.email == employee.email
    ).first()

    if existing_employee:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    db_employee = models.Employee(
        name=employee.name,
        age=employee.age,
        gender= employee.gender,
        department= employee.department,
        email= employee.email
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee) 
    return db_employee


def get_employees(db: Session, skip: int = 0, limit: int = 100):    
   return db.query(models.Employee).offset(skip).limit(limit).all()

def get_employee_by_id(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()

def get_employee_by_department(db: Session, department: str):
    return db.query(models.Employee).filter(models.Employee.department.ilike(f"%{department}%")
    ).all()

def get_employee_by_email(db: Session, email: str):
    return db.query(models.Employee).filter(models.Employee.email.ilike(f"%{email}%")).first()

def get_employee_by_gender(db: Session, gender: str):
    return db.query(models.Employee).filter(models.Employee.gender.ilike(gender)).all()

def get_employee_by_age(db: Session, age: int):
    return db.query(models.Employee).filter(models.Employee.age == age).all()

def get_employee_by_name(db: Session, name: str):
    return db.query(models.Employee).filter(models.Employee.name.ilike(f"%{name}%")).all()


def update_employee(db: Session, employee_id: int, employee: schemas.EmployeeUpdate):
    db_employee = db.query(models.Employee).filter(models.Employee.id == employee_id).first()
    if db_employee:
        db_employee.name = employee.name
        db_employee.age = employee.age
        db_employee.gender = employee.gender
        db_employee.department = employee.department
        db_employee.email = employee.email
        db.commit()
        db.refresh(db_employee)
    return db_employee


def delete_employee(db: Session, employee_id: int):
    db_employee = db.query(models.Employee).filter(models.Employee.id == employee_id).first()
    if db_employee:
        db.delete(db_employee)
        db.commit()
    return db_employee


