from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class EmployeeBase(BaseModel):
    name: str = Field(..., min_length=2)
    age: int = Field(..., ge=18, le=65)
    gender: str
    department: str
    email: EmailStr

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    department: Optional[str] = None
    email: Optional[EmailStr] = None

class EmployeeOut(EmployeeBase): 
    id: int

    class Config:
        orm_mode = True