# app/api/disenrollments.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import models
from app.db.config import get_db
from app.schemas.disenrollment import DisenrollmentIn, DisenrollmentOut

router = APIRouter(prefix="/v1/users", tags=["disenrollments"])


# 🔹 Get all disenrollments
@router.get("/disenrollments", response_model=list[DisenrollmentOut])
def get_disenrollments(db: Session = Depends(get_db)):
    return db.query(models.Disenrollment).all()


# 🔹 Get a single disenrollment by ID
@router.get("/disenrollments/{disenrollment_id}", response_model=DisenrollmentOut)
def get_disenrollment(disenrollment_id: int, db: Session = Depends(get_db)):
    obj = (
        db.query(models.Disenrollment)
        .filter(models.Disenrollment.id == disenrollment_id)
        .first()
    )
    if not obj:
        raise HTTPException(status_code=404, detail="Disenrollment not found")
    return obj


# 🔹 Create a disenrollment
@router.post("/disenrollments", response_model=DisenrollmentOut)
def create_disenrollment(payload: DisenrollmentIn, db: Session = Depends(get_db)):
    obj = models.Disenrollment(**payload.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# 🔹 Update a disenrollment
@router.put("/disenrollments/{disenrollment_id}", response_model=DisenrollmentOut)
def update_disenrollment(
    disenrollment_id: int, payload: DisenrollmentIn, db: Session = Depends(get_db)
):
    obj = (
        db.query(models.Disenrollment)
        .filter(models.Disenrollment.id == disenrollment_id)
        .first()
    )
    if not obj:
        raise HTTPException(status_code=404, detail="Disenrollment not found")
    obj.supervisor_id = payload.supervisor_id
    obj.creator_id = payload.creator_id
    db.commit()
    db.refresh(obj)
    return obj


# 🔹 Delete a disenrollment
@router.delete("/disenrollments/{disenrollment_id}")
def delete_disenrollment(disenrollment_id: int, db: Session = Depends(get_db)):
    obj = (
        db.query(models.Disenrollment)
        .filter(models.Disenrollment.id == disenrollment_id)
        .first()
    )
    if not obj:
        raise HTTPException(status_code=404, detail="Disenrollment not found")
    db.delete(obj)
    db.commit()
    return {"detail": "Disenrollment deleted"}
