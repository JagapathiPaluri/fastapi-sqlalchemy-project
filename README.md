# FastAPI Employee Management API

This is a simple backend project built using FastAPI and SQLAlchemy for managing employee data.  
It supports basic CRUD operations along with search functionality.

## Features

- Create new employee
- Get all employees
- Get employee by ID
- Update employee details
- Delete employee
- Search employees by:
  - Name
  - Department
  - Gender
  - Email



## Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Python

## Project Structure
fastapi-sqlalchemy-project/
│
├── main.py             # FastAPI routes
├── models.py           # SQLAlchemy database models
├── schemas.py          # Pydantic schemas and validation
├── crud.py             # Database CRUD operations
├── database.py         # Database connection setup
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
├── .gitignore          # Ignored files/folders
└── EmployeeManagementRESTAPI.db   # SQLite database