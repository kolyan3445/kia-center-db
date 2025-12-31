from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import logging

from app.database import get_db
from app import crud, schemas

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/", response_model=schemas.Insurance, status_code=status.HTTP_201_CREATED)
def create_insurance(insurance: schemas.InsuranceCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_insurance(db=db, insurance=insurance)
    except Exception as e:
        logger.error(f"Error creating insurance: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not create insurance"
        )

@router.get("/", response_model=List[schemas.Insurance])
def read_insurances(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_insurances(db, skip=skip, limit=limit)

@router.get("/{insurance_id}", response_model=schemas.Insurance)
def read_insurance(insurance_id: int, db: Session = Depends(get_db)):
    db_insurance = crud.get_insurance(db, insurance_id=insurance_id)
    if db_insurance is None:
        logger.warning(f"Insurance with id {insurance_id} not found")
        raise HTTPException(status_code=404, detail="Insurance not found")
    return db_insurance

@router.put("/{insurance_id}", response_model=schemas.Insurance)
def update_insurance(insurance_id: int, insurance: schemas.InsuranceUpdate, db: Session = Depends(get_db)):
    db_insurance = crud.update_insurance(db, insurance_id=insurance_id, insurance_update=insurance)
    if db_insurance is None:
        raise HTTPException(status_code=404, detail="Insurance not found")
    return db_insurance

@router.delete("/{insurance_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_insurance(insurance_id: int, db: Session = Depends(get_db)):
    success = crud.delete_insurance(db, insurance_id=insurance_id)
    if not success:
        raise HTTPException(status_code=404, detail="Insurance not found")
    return None