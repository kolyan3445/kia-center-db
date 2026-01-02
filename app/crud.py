from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from typing import List, Optional
import logging
from uuid import UUID
from app import models, schemas

logger = logging.getLogger(__name__)

# Buyer CRUD
def get_buyer(db: Session, buyer_id: int) -> Optional[models.Buyer]:
    logger.info(f"Fetching buyer with ID: {buyer_id}")
    return db.query(models.Buyer).filter(models.Buyer.buyer_id == buyer_id).first()

def get_buyers(db: Session, skip: int = 0, limit: int = 100) -> List[models.Buyer]:
    logger.info(f"Fetching buyers with skip: {skip}, limit: {limit}")
    return db.query(models.Buyer).offset(skip).limit(limit).all()

def create_buyer(db: Session, buyer: schemas.BuyerCreate) -> models.Buyer:
    logger.info(f"Creating buyer: {buyer.name}")
    db_buyer = models.Buyer(**buyer.dict())
    db.add(db_buyer)
    db.commit()
    db.refresh(db_buyer)
    logger.info(f"Buyer created with ID: {db_buyer.buyer_id}")
    return db_buyer

def update_buyer(db: Session, buyer_id: int, buyer_update: schemas.BuyerUpdate) -> Optional[models.Buyer]:
    logger.info(f"Updating buyer with ID: {buyer_id}")
    db_buyer = get_buyer(db, buyer_id)
    if db_buyer:
        update_data = buyer_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_buyer, field, value)
        db.commit()
        db.refresh(db_buyer)
        logger.info(f"Buyer with ID {buyer_id} updated successfully")
    else:
        logger.warning(f"Buyer with ID {buyer_id} not found for update")
    return db_buyer

def delete_buyer(db: Session, buyer_id: int) -> bool:
    logger.info(f"Deleting buyer with ID: {buyer_id}")
    db_buyer = get_buyer(db, buyer_id)
    if db_buyer:
        db.delete(db_buyer)
        db.commit()
        logger.info(f"Buyer with ID {buyer_id} deleted successfully")
        return True
    logger.warning(f"Buyer with ID {buyer_id} not found for deletion")
    return False

# Customer Document CRUD
def get_customer_document(db: Session, document_id: int) -> Optional[models.CustomerDocument]:
    logger.info(f"Fetching customer document with ID: {document_id}")
    return db.query(models.CustomerDocument).filter(models.CustomerDocument.document_id == document_id).first()

def get_customer_documents(db: Session, skip: int = 0, limit: int = 100) -> List[models.CustomerDocument]:
    logger.info(f"Fetching customer documents with skip: {skip}, limit: {limit}")
    return db.query(models.CustomerDocument).offset(skip).limit(limit).all()

def create_customer_document(db: Session, document: schemas.CustomerDocumentCreate) -> models.CustomerDocument:
    logger.info(f"Creating customer document for buyer: {document.buyer_id}")
    # Validate foreign key
    if not get_buyer(db, document.buyer_id):
        raise ValueError(f"Buyer with id {document.buyer_id} not found")
    db_document = models.CustomerDocument(**document.dict())
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    logger.info(f"Customer document created with ID: {db_document.document_id}")
    return db_document

def update_customer_document(db: Session, document_id: int, document_update: schemas.CustomerDocumentUpdate) -> Optional[models.CustomerDocument]:
    logger.info(f"Updating customer document with ID: {document_id}")
    db_document = get_customer_document(db, document_id)
    if db_document:
        update_data = document_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_document, field, value)
        db.commit()
        db.refresh(db_document)
        logger.info(f"Customer document with ID {document_id} updated successfully")
    else:
        logger.warning(f"Customer document with ID {document_id} not found for update")
    return db_document

def delete_customer_document(db: Session, document_id: int) -> bool:
    logger.info(f"Deleting customer document with ID: {document_id}")
    db_document = get_customer_document(db, document_id)
    if db_document:
        db.delete(db_document)
        db.commit()
        logger.info(f"Customer document with ID {document_id} deleted successfully")
        return True
    logger.warning(f"Customer document with ID {document_id} not found for deletion")
    return False

# Employee CRUD
def get_employee(db: Session, employee_id: int) -> Optional[models.Employee]:
    logger.info(f"Fetching employee with ID: {employee_id}")
    return db.query(models.Employee).filter(models.Employee.employee_id == employee_id).first()

def get_employees(db: Session, skip: int = 0, limit: int = 100) -> List[models.Employee]:
    logger.info(f"Fetching employees with skip: {skip}, limit: {limit}")
    return db.query(models.Employee).offset(skip).limit(limit).all()

def create_employee(db: Session, employee: schemas.EmployeeCreate) -> models.Employee:
    logger.info(f"Creating employee: {employee.name}")
    db_employee = models.Employee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    logger.info(f"Employee created with ID: {db_employee.employee_id}")
    return db_employee

def update_employee(db: Session, employee_id: int, employee_update: schemas.EmployeeUpdate) -> Optional[models.Employee]:
    logger.info(f"Updating employee with ID: {employee_id}")
    db_employee = get_employee(db, employee_id)
    if db_employee:
        update_data = employee_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_employee, field, value)
        db.commit()
        db.refresh(db_employee)
        logger.info(f"Employee with ID {employee_id} updated successfully")
    else:
        logger.warning(f"Employee with ID {employee_id} not found for update")
    return db_employee

def delete_employee(db: Session, employee_id: int) -> bool:
    logger.info(f"Deleting employee with ID: {employee_id}")
    db_employee = get_employee(db, employee_id)
    if db_employee:
        db.delete(db_employee)
        db.commit()
        logger.info(f"Employee with ID {employee_id} deleted successfully")
        return True
    logger.warning(f"Employee with ID {employee_id} not found for deletion")
    return False

# Service CRUD
def get_service(db: Session, service_id: int) -> Optional[models.Service]:
    logger.info(f"Fetching service with ID: {service_id}")
    return db.query(models.Service).filter(models.Service.service_id == service_id).first()

def get_services(db: Session, skip: int = 0, limit: int = 100) -> List[models.Service]:
    logger.info(f"Fetching services with skip: {skip}, limit: {limit}")
    return db.query(models.Service).offset(skip).limit(limit).all()

def create_service(db: Session, service: schemas.ServiceCreate) -> models.Service:
    logger.info(f"Creating service: {service.name}")
    # Validate foreign key
    if not get_warehouse(db, service.warehouse_id):
        raise ValueError(f"Warehouse with id {service.warehouse_id} not found")
    db_service = models.Service(**service.dict())
    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    logger.info(f"Service created with ID: {db_service.service_id}")
    return db_service

def update_service(db: Session, service_id: int, service_update: schemas.ServiceUpdate) -> Optional[models.Service]:
    logger.info(f"Updating service with ID: {service_id}")
    db_service = get_service(db, service_id)
    if db_service:
        update_data = service_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_service, field, value)
        db.commit()
        db.refresh(db_service)
        logger.info(f"Service with ID {service_id} updated successfully")
    else:
        logger.warning(f"Service with ID {service_id} not found for update")
    return db_service

def delete_service(db: Session, service_id: int) -> bool:
    logger.info(f"Deleting service with ID: {service_id}")
    db_service = get_service(db, service_id)
    if db_service:
        db.delete(db_service)
        db.commit()
        logger.info(f"Service with ID {service_id} deleted successfully")
        return True
    logger.warning(f"Service with ID {service_id} not found for deletion")
    return False

# Warehouse CRUD
def get_warehouse(db: Session, warehouse_id: int) -> Optional[models.Warehouse]:
    logger.info(f"Fetching warehouse with ID: {warehouse_id}")
    return db.query(models.Warehouse).filter(models.Warehouse.warehouse_id == warehouse_id).first()

def get_warehouses(db: Session, skip: int = 0, limit: int = 100) -> List[models.Warehouse]:
    logger.info(f"Fetching warehouses with skip: {skip}, limit: {limit}")
    return db.query(models.Warehouse).offset(skip).limit(limit).all()

def create_warehouse(db: Session, warehouse: schemas.WarehouseCreate) -> models.Warehouse:
    logger.info(f"Creating warehouse: {warehouse.name}")
    # Validate foreign key
    if not get_supplier(db, warehouse.supplier_id):
        raise ValueError(f"Supplier with id {warehouse.supplier_id} not found")
    db_warehouse = models.Warehouse(**warehouse.dict())
    db.add(db_warehouse)
    db.commit()
    db.refresh(db_warehouse)
    logger.info(f"Warehouse created with ID: {db_warehouse.warehouse_id}")
    return db_warehouse

def update_warehouse(db: Session, warehouse_id: int, warehouse_update: schemas.WarehouseUpdate) -> Optional[models.Warehouse]:
    logger.info(f"Updating warehouse with ID: {warehouse_id}")
    db_warehouse = get_warehouse(db, warehouse_id)
    if db_warehouse:
        update_data = warehouse_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_warehouse, field, value)
        db.commit()
        db.refresh(db_warehouse)
        logger.info(f"Warehouse with ID {warehouse_id} updated successfully")
    else:
        logger.warning(f"Warehouse with ID {warehouse_id} not found for update")
    return db_warehouse

def delete_warehouse(db: Session, warehouse_id: int) -> bool:
    logger.info(f"Deleting warehouse with ID: {warehouse_id}")
    db_warehouse = get_warehouse(db, warehouse_id)
    if db_warehouse:
        db.delete(db_warehouse)
        db.commit()
        logger.info(f"Warehouse with ID {warehouse_id} deleted successfully")
        return True
    logger.warning(f"Warehouse with ID {warehouse_id} not found for deletion")
    return False

# Supplier CRUD
def get_supplier(db: Session, supplier_id: int) -> Optional[models.Supplier]:
    logger.info(f"Fetching supplier with ID: {supplier_id}")
    return db.query(models.Supplier).filter(models.Supplier.supplier_id == supplier_id).first()

def get_suppliers(db: Session, skip: int = 0, limit: int = 100) -> List[models.Supplier]:
    logger.info(f"Fetching suppliers with skip: {skip}, limit: {limit}")
    return db.query(models.Supplier).offset(skip).limit(limit).all()

def create_supplier(db: Session, supplier: schemas.SupplierCreate) -> models.Supplier:
    logger.info(f"Creating supplier: {supplier.name}")
    db_supplier = models.Supplier(**supplier.dict())
    db.add(db_supplier)
    db.commit()
    db.refresh(db_supplier)
    logger.info(f"Supplier created with ID: {db_supplier.supplier_id}")
    return db_supplier

def update_supplier(db: Session, supplier_id: int, supplier_update: schemas.SupplierUpdate) -> Optional[models.Supplier]:
    logger.info(f"Updating supplier with ID: {supplier_id}")
    db_supplier = get_supplier(db, supplier_id)
    if db_supplier:
        update_data = supplier_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_supplier, field, value)
        db.commit()
        db.refresh(db_supplier)
        logger.info(f"Supplier with ID {supplier_id} updated successfully")
    else:
        logger.warning(f"Supplier with ID {supplier_id} not found for update")
    return db_supplier

def delete_supplier(db: Session, supplier_id: int) -> bool:
    logger.info(f"Deleting supplier with ID: {supplier_id}")
    db_supplier = get_supplier(db, supplier_id)
    if db_supplier:
        db.delete(db_supplier)
        db.commit()
        logger.info(f"Supplier with ID {supplier_id} deleted successfully")
        return True
    logger.warning(f"Supplier with ID {supplier_id} not found for deletion")
    return False

# Car CRUD
def get_car(db: Session, car_id: int) -> Optional[models.Car]:
    logger.info(f"Fetching car with ID: {car_id}")
    return db.query(models.Car).filter(models.Car.car_id == car_id).first()

def get_cars(db: Session, skip: int = 0, limit: int = 100) -> List[models.Car]:
    logger.info(f"Fetching cars with skip: {skip}, limit: {limit}")
    return db.query(models.Car).offset(skip).limit(limit).all()

def create_car(db: Session, car: schemas.CarCreate) -> models.Car:
    logger.info(f"Creating car: {car.model} - {car.vin}")
    db_car = models.Car(**car.dict())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    logger.info(f"Car created with ID: {db_car.car_id}")
    return db_car

def update_car(db: Session, car_id: int, car_update: schemas.CarUpdate) -> Optional[models.Car]:
    logger.info(f"Updating car with ID: {car_id}")
    db_car = get_car(db, car_id)
    if db_car:
        update_data = car_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_car, field, value)
        db.commit()
        db.refresh(db_car)
        logger.info(f"Car with ID {car_id} updated successfully")
    else:
        logger.warning(f"Car with ID {car_id} not found for update")
    return db_car

def delete_car(db: Session, car_id: int) -> bool:
    logger.info(f"Deleting car with ID: {car_id}")
    db_car = get_car(db, car_id)
    if db_car:
        db.delete(db_car)
        db.commit()
        logger.info(f"Car with ID {car_id} deleted successfully")
        return True
    logger.warning(f"Car with ID {car_id} not found for deletion")
    return False

# Purchase CRUD
def get_purchase(db: Session, purchase_id: int) -> Optional[models.Purchase]:
    logger.info(f"Fetching purchase with ID: {purchase_id}")
    return db.query(models.Purchase).filter(models.Purchase.purchase_id == purchase_id).first()

def get_purchases(db: Session, skip: int = 0, limit: int = 100) -> List[models.Purchase]:
    logger.info(f"Fetching purchases with skip: {skip}, limit: {limit}")
    return db.query(models.Purchase).offset(skip).limit(limit).all()

def create_purchase(db: Session, purchase: schemas.PurchaseCreate) -> models.Purchase:
    logger.info(f"Creating purchase for buyer: {purchase.buyer_id}")
    # Validate foreign keys
    if not get_buyer(db, purchase.buyer_id):
        raise ValueError(f"Buyer with id {purchase.buyer_id} not found")
    if not get_employee(db, purchase.employee_id):
        raise ValueError(f"Employee with id {purchase.employee_id} not found")
    if purchase.service_id is not None and not get_service(db, purchase.service_id):
        raise ValueError(f"Service with id {purchase.service_id} not found")
    if not get_car(db, purchase.car_id):
        raise ValueError(f"Car with id {purchase.car_id} not found")
    db_purchase = models.Purchase(**purchase.dict())
    db.add(db_purchase)
    db.commit()
    db.refresh(db_purchase)
    logger.info(f"Purchase created with ID: {db_purchase.purchase_id}")
    return db_purchase

def update_purchase(db: Session, purchase_id: int, purchase_update: schemas.PurchaseUpdate) -> Optional[models.Purchase]:
    logger.info(f"Updating purchase with ID: {purchase_id}")
    db_purchase = get_purchase(db, purchase_id)
    if db_purchase:
        update_data = purchase_update.dict(exclude_unset=True)
        # Validate foreign keys if they are being updated
        if 'buyer_id' in update_data and not get_buyer(db, update_data['buyer_id']):
            raise ValueError(f"Buyer with id {update_data['buyer_id']} not found")
        if 'employee_id' in update_data and not get_employee(db, update_data['employee_id']):
            raise ValueError(f"Employee with id {update_data['employee_id']} not found")
        if 'service_id' in update_data and update_data['service_id'] is not None and not get_service(db, update_data['service_id']):
            raise ValueError(f"Service with id {update_data['service_id']} not found")
        if 'car_id' in update_data and not get_car(db, update_data['car_id']):
            raise ValueError(f"Car with id {update_data['car_id']} not found")
        for field, value in update_data.items():
            setattr(db_purchase, field, value)
        db.commit()
        db.refresh(db_purchase)
        logger.info(f"Purchase with ID {purchase_id} updated successfully")
    else:
        logger.warning(f"Purchase with ID {purchase_id} not found for update")
    return db_purchase

def delete_purchase(db: Session, purchase_id: int) -> bool:
    logger.info(f"Deleting purchase with ID: {purchase_id}")
    db_purchase = get_purchase(db, purchase_id)
    if db_purchase:
        db.delete(db_purchase)
        db.commit()
        logger.info(f"Purchase with ID {purchase_id} deleted successfully")
        return True
    logger.warning(f"Purchase with ID {purchase_id} not found for deletion")
    return False

# Subscription CRUD
def get_subscription(db: Session, contract_id: UUID) -> Optional[models.Subscription]:
    logger.info(f"Fetching subscription with contract ID: {contract_id}")
    return db.query(models.Subscription).filter(models.Subscription.contract_id == contract_id).first()

def get_subscriptions(db: Session, skip: int = 0, limit: int = 100) -> List[models.Subscription]:
    logger.info(f"Fetching subscriptions with skip: {skip}, limit: {limit}")
    return db.query(models.Subscription).offset(skip).limit(limit).all()

def create_subscription(db: Session, subscription: schemas.SubscriptionCreate) -> models.Subscription:
    logger.info(f"Creating subscription")
    # Validate foreign keys
    if not get_service(db, subscription.service_id):
        raise ValueError(f"Service with id {subscription.service_id} not found")
    if not get_purchase(db, subscription.purchase_id):
        raise ValueError(f"Purchase with id {subscription.purchase_id} not found")
    db_subscription = models.Subscription(**subscription.dict())
    db.add(db_subscription)
    db.commit()
    db.refresh(db_subscription)
    logger.info(f"Subscription created with contract ID: {db_subscription.contract_id}")
    return db_subscription

def update_subscription(db: Session, contract_id: UUID, subscription_update: schemas.SubscriptionUpdate) -> Optional[models.Subscription]:
    logger.info(f"Updating subscription with contract ID: {contract_id}")
    db_subscription = get_subscription(db, contract_id)
    if db_subscription:
        update_data = subscription_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_subscription, field, value)
        db.commit()
        db.refresh(db_subscription)
        logger.info(f"Subscription with contract ID {contract_id} updated successfully")
    else:
        logger.warning(f"Subscription with contract ID {contract_id} not found for update")
    return db_subscription

def delete_subscription(db: Session, contract_id: UUID) -> bool:
    logger.info(f"Deleting subscription with contract ID: {contract_id}")
    db_subscription = get_subscription(db, contract_id)
    if db_subscription:
        db.delete(db_subscription)
        db.commit()
        logger.info(f"Subscription with contract ID {contract_id} deleted successfully")
        return True
    logger.warning(f"Subscription with contract ID {contract_id} not found for deletion")
    return False

# Registration CRUD
def get_registration(db: Session, registration_id: int) -> Optional[models.Registration]:
    logger.info(f"Fetching registration with ID: {registration_id}")
    return db.query(models.Registration).filter(models.Registration.registration_id == registration_id).first()

def get_registrations(db: Session, skip: int = 0, limit: int = 100) -> List[models.Registration]:
    logger.info(f"Fetching registrations with skip: {skip}, limit: {limit}")
    return db.query(models.Registration).offset(skip).limit(limit).all()

def create_registration(db: Session, registration: schemas.RegistrationCreate) -> models.Registration:
    logger.info(f"Creating registration for car: {registration.car_id}")
    # Validate foreign key
    if not get_car(db, registration.car_id):
        raise ValueError(f"Car with id {registration.car_id} not found")
    db_registration = models.Registration(**registration.dict())
    db.add(db_registration)
    db.commit()
    db.refresh(db_registration)
    logger.info(f"Registration created with ID: {db_registration.registration_id}")
    return db_registration

def update_registration(db: Session, registration_id: int, registration_update: schemas.RegistrationUpdate) -> Optional[models.Registration]:
    logger.info(f"Updating registration with ID: {registration_id}")
    db_registration = get_registration(db, registration_id)
    if db_registration:
        update_data = registration_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_registration, field, value)
        db.commit()
        db.refresh(db_registration)
        logger.info(f"Registration with ID {registration_id} updated successfully")
    else:
        logger.warning(f"Registration with ID {registration_id} not found for update")
    return db_registration

def delete_registration(db: Session, registration_id: int) -> bool:
    logger.info(f"Deleting registration with ID: {registration_id}")
    db_registration = get_registration(db, registration_id)
    if db_registration:
        db.delete(db_registration)
        db.commit()
        logger.info(f"Registration with ID {registration_id} deleted successfully")
        return True
    logger.warning(f"Registration with ID {registration_id} not found for deletion")
    return False

# Insurance CRUD
def get_insurance(db: Session, insurance_id: int) -> Optional[models.Insurance]:
    logger.info(f"Fetching insurance with ID: {insurance_id}")
    return db.query(models.Insurance).filter(models.Insurance.insurance_id == insurance_id).first()

def get_insurances(db: Session, skip: int = 0, limit: int = 100) -> List[models.Insurance]:
    logger.info(f"Fetching insurances with skip: {skip}, limit: {limit}")
    return db.query(models.Insurance).offset(skip).limit(limit).all()

def create_insurance(db: Session, insurance: schemas.InsuranceCreate) -> models.Insurance:
    logger.info(f"Creating insurance for car: {insurance.car_id}")
    # Validate foreign key
    if not get_car(db, insurance.car_id):
        raise ValueError(f"Car with id {insurance.car_id} not found")
    db_insurance = models.Insurance(**insurance.dict())
    db.add(db_insurance)
    db.commit()
    db.refresh(db_insurance)
    logger.info(f"Insurance created with ID: {db_insurance.insurance_id}")
    return db_insurance

def update_insurance(db: Session, insurance_id: int, insurance_update: schemas.InsuranceUpdate) -> Optional[models.Insurance]:
    logger.info(f"Updating insurance with ID: {insurance_id}")
    db_insurance = get_insurance(db, insurance_id)
    if db_insurance:
        update_data = insurance_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_insurance, field, value)
        db.commit()
        db.refresh(db_insurance)
        logger.info(f"Insurance with ID {insurance_id} updated successfully")
    else:
        logger.warning(f"Insurance with ID {insurance_id} not found for update")
    return db_insurance

def delete_insurance(db: Session, insurance_id: int) -> bool:
    logger.info(f"Deleting insurance with ID: {insurance_id}")
    db_insurance = get_insurance(db, insurance_id)
    if db_insurance:
        db.delete(db_insurance)
        db.commit()
        logger.info(f"Insurance with ID {insurance_id} deleted successfully")
        return True
    logger.warning(f"Insurance with ID {insurance_id} not found for deletion")
    return False