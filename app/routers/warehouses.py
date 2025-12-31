from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import logging

from app.database import get_db
from app import crud, schemas

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/", response_model=schemas.Warehouse, status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse: schemas.WarehouseCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_warehouse(db=db, warehouse=warehouse)
    except Exception as e:
        logger.error(f"Error creating warehouse: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not create warehouse"
        )

@router.get("/", response_model=List[schemas.Warehouse])
def read_warehouses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_warehouses(db, skip=skip, limit=limit)

@router.get("/{warehouse_id}", response_model=schemas.Warehouse)
def read_warehouse(warehouse_id: int, db: Session = Depends(get_db)):
    db_warehouse = crud.get_warehouse(db, warehouse_id=warehouse_id)
    if db_warehouse is None:
        logger.warning(f"Warehouse with id {warehouse_id} not found")
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return db_warehouse

@router.put("/{warehouse_id}", response_model=schemas.Warehouse)
def update_warehouse(warehouse_id: int, warehouse: schemas.WarehouseUpdate, db: Session = Depends(get_db)):
    db_warehouse = crud.update_warehouse(db, warehouse_id=warehouse_id, warehouse_update=warehouse)
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return db_warehouse

@router.delete("/{warehouse_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_warehouse(warehouse_id: int, db: Session = Depends(get_db)):
    success = crud.delete_warehouse(db, warehouse_id=warehouse_id)
    if not success:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return None