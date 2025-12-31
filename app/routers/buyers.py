from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import logging

from app.database import get_db
from app import crud, schemas

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/", response_model=schemas.Buyer, status_code=status.HTTP_201_CREATED)
def create_buyer(buyer: schemas.BuyerCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_buyer(db=db, buyer=buyer)
    except Exception as e:
        logger.error(f"Error creating buyer: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not create buyer"
        )

@router.get("/", response_model=List[schemas.Buyer])
def read_buyers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_buyers(db, skip=skip, limit=limit)

@router.get("/{buyer_id}", response_model=schemas.Buyer)
def read_buyer(buyer_id: int, db: Session = Depends(get_db)):
    db_buyer = crud.get_buyer(db, buyer_id=buyer_id)
    if db_buyer is None:
        logger.warning(f"Buyer with id {buyer_id} not found")
        raise HTTPException(status_code=404, detail="Buyer not found")
    return db_buyer

@router.put("/{buyer_id}", response_model=schemas.Buyer)
def update_buyer(buyer_id: int, buyer: schemas.BuyerUpdate, db: Session = Depends(get_db)):
    db_buyer = crud.update_buyer(db, buyer_id=buyer_id, buyer_update=buyer)
    if db_buyer is None:
        raise HTTPException(status_code=404, detail="Buyer not found")
    return db_buyer

@router.delete("/{buyer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_buyer(buyer_id: int, db: Session = Depends(get_db)):
    success = crud.delete_buyer(db, buyer_id=buyer_id)
    if not success:
        raise HTTPException(status_code=404, detail="Buyer not found")
    return None