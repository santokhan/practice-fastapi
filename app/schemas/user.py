# app/schemas/user.py
from typing import Optional
from pydantic import BaseModel

from app.schemas.disenrollment import DisenrollmentOut

class UserBase(BaseModel):
    name: str

class UserIn(UserBase):
    pass

class UserOut(UserBase):
    id: int
    
    created_disenrollments: Optional[list["DisenrollmentOut"]] = None
    supervised_disenrollments: Optional[list["DisenrollmentOut"]] = None

    class Config:
        from_attributes = True
