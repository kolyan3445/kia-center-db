from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import logging

from app.database import get_db
from app import crud, schemas

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/", response_model=schemas.Registration, status_code=status.HTTP_201_CREATED)
def create_registration(registration: schemas.RegistrationCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_registration(db=db, registration=registration)
    except Exception as e:
        logger.error(f"Error creating registration: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not create registration"
        )

@router.get("/", response_model=List[schemas.Registration])
def read_registrations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_registrations(db, skip=skip, limit=limit)

@router.get("/{registration_id}", response_model=schemas.Registration)
def read_registration(registration_id: int, db: Session = Depends(get_db)):
    db_registration = crud.get_registration(db, registration_id=registration_id)
    if db_registration is None:
        logger.warning(f"Registration with id {registration_id} not found")
        raise HTTPException(status_code=404, detail="Registration not found")
    return db_registration

@router.put("/{registration_id}", response_model=schemas.Registration)
def update_registration(registration_id: int, registration: schemas.RegistrationUpdate, db: Session = Depends(get_db)):
    db_registration = crud.update_registration(db, registration_id=registration_id, registration_update=registration)
    if db_registration is None:
        raise HTTPException(status_code=404, detail="Registration not found")
    return db_registration

@router.delete("/{registration_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_registration(registration_id: int, db: Session = Depends(get_db)):
    success = crud.delete_registration(db, registration_id=registration_id)
    if not success:
        raise HTTPException(status_code=404, detail="Registration not found")
    return None