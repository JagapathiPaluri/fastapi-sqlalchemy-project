from unicodedata import name

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
#database.py variables and functions
from database import sessionLocal, engine, Base
#models for database tables and schemas for data validation and crud for 
import models, schemas, crud
from typing import List

Base.metadata.create_all(bind=engine)

app =FastAPI()

#dependency to get the database session
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/employees/", response_model=schemas.EmployeeOut)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    db_employee = crud.create_employee(db, employee)
    return db_employee                                                                                                                                  

#get all employee 
@app.get("/employees", response_model=List[schemas.EmployeeOut])
def get_employees(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_employees(db, skip=skip, limit=limit)   

#get employee by id
@app.get("/employees/{employee_id}", response_model=schemas.EmployeeOut)    
def read_employee(employee_id: int, db: Session = Depends(get_db)):
    db_employee = crud.get_employee(db, employee_id)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee

#get employee by department
@app.get("/employees/department/{department}", response_model=List[schemas.EmployeeOut])
def get_by_department(department: str, db: Session = Depends(get_db)):
    return crud.get_employee_by_department(db, department)

#get employee by email
@app.get("/employees/email/{email}", response_model=schemas.EmployeeOut)    
def read_employee(email: str, db: Session = Depends(get_db)):
    db_employee = crud.get_employee_by_email(db, email)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee

#get employee by Gender
@app.get("/employees/gender/{gender}", response_model=List[schemas.EmployeeOut])    
def read_employee(gender: str, db: Session = Depends(get_db)):
    db_employee = crud.get_employee_by_gender(db, gender)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee


#get employee by age
@app.get("/employee/age/{age}", response_model=List[schemas.EmployeeOut])    
def read_employee(age: int, db: Session = Depends(get_db)):
    db_employee = crud.get_employee_by_age(db, age)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee

 
#get employee by name
@app.get("/employees/name/{name}", response_model=List[schemas.EmployeeOut])    
def read_employee(name: str, db: Session = Depends(get_db)):
    db_employee = crud.get_employee_by_name(db, name)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee


#update employee by id
@app.put("/employees/{employee_id}", response_model=schemas.EmployeeOut)
def update_employee(employee_id: int, employee: schemas.EmployeeUpdate, db: Session = Depends(get_db)):
    db_employee = crud.update_employee(db, employee_id, employee)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee

 
#delete employee by id
@app.delete("/employees/{employee_id}", response_model=schemas.EmployeeOut)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    db_employee = crud.delete_employee(db, employee_id)
    if db_employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_employee



