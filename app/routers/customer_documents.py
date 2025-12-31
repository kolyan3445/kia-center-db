from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import logging

from app.database import get_db
from app import crud, schemas

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/", response_model=schemas.CustomerDocument, status_code=status.HTTP_201_CREATED)
def create_customer_document(document: schemas.CustomerDocumentCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_customer_document(db=db, document=document)
    except Exception as e:
        logger.error(f"Error creating customer document: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Could not create customer document"
        )

@router.get("/", response_model=List[schemas.CustomerDocument])
def read_customer_documents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_customer_documents(db, skip=skip, limit=limit)

@router.get("/{document_id}", response_model=schemas.CustomerDocument)
def read_customer_document(document_id: int, db: Session = Depends(get_db)):
    db_document = crud.get_customer_document(db, document_id=document_id)
    if db_document is None:
        logger.warning(f"Customer document with id {document_id} not found")
        raise HTTPException(status_code=404, detail="Customer document not found")
    return db_document

@router.put("/{document_id}", response_model=schemas.CustomerDocument)
def update_customer_document(document_id: int, document: schemas.CustomerDocumentUpdate, db: Session = Depends(get_db)):
    db_document = crud.update_customer_document(db, document_id=document_id, document_update=document)
    if db_document is None:
        raise HTTPException(status_code=404, detail="Customer document not found")
    return db_document

@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer_document(document_id: int, db: Session = Depends(get_db)):
    success = crud.delete_customer_document(db, document_id=document_id)
    if not success:
        raise HTTPException(status_code=404, detail="Customer document not found")
    return None