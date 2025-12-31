from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import logging
from uuid import UUID

from app.database import get_db
from app import crud, schemas

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/", response_model=schemas.Subscription, status_code=status.HTTP_201_CREATED)
def create_subscription(subscription: schemas.SubscriptionCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_subscription(db=db, subscription=subscription)
    except Exception as e:
        logger.error(f"Error creating subscription: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not create subscription"
        )

@router.get("/", response_model=List[schemas.Subscription])
def read_subscriptions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_subscriptions(db, skip=skip, limit=limit)

@router.get("/{contract_id}", response_model=schemas.Subscription)
def read_subscription(contract_id: UUID, db: Session = Depends(get_db)):
    db_subscription = crud.get_subscription(db, contract_id=contract_id)
    if db_subscription is None:
        logger.warning(f"Subscription with contract id {contract_id} not found")
        raise HTTPException(status_code=404, detail="Subscription not found")
    return db_subscription

@router.put("/{contract_id}", response_model=schemas.Subscription)
def update_subscription(contract_id: UUID, subscription: schemas.SubscriptionUpdate, db: Session = Depends(get_db)):
    db_subscription = crud.update_subscription(db, contract_id=contract_id, subscription_update=subscription)
    if db_subscription is None:
        raise HTTPException(status_code=404, detail="Subscription not found")
    return db_subscription

@router.delete("/{contract_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_subscription(contract_id: UUID, db: Session = Depends(get_db)):
    success = crud.delete_subscription(db, contract_id=contract_id)
    if not success:
        raise HTTPException(status_code=404, detail="Subscription not found")
    return None