# app/schemas/disenrollment.py
from pydantic import BaseModel


class DisenrollmentBase(BaseModel):
    supervisor_id: int
    creator_id: int | None = None


class DisenrollmentIn(DisenrollmentBase):
    pass


class DisenrollmentOut(DisenrollmentBase):
    id: int

    class Config:
        from_attributes = True
