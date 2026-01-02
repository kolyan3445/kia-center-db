from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List
from datetime import datetime, date
from uuid import UUID

# Buyer schemas
class BuyerBase(BaseModel):
    personal_discount_percent: int
    name: str
    birth_date: datetime
    phone: str
    email: EmailStr

    @validator('personal_discount_percent')
    def discount_percent_range(cls, v):
        if not (0 <= v <= 100):
            raise ValueError('Personal discount percent must be between 0 and 100')
        return v

class BuyerCreate(BuyerBase):
    pass

class BuyerUpdate(BaseModel):
    personal_discount_percent: Optional[int] = None
    name: Optional[str] = None
    birth_date: Optional[datetime] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class Buyer(BuyerBase):
    buyer_id: int

    class Config:
        from_attributes = True

# Customer Document schemas
class CustomerDocumentBase(BaseModel):
    document_type: str
    series_number: str
    issue_date: date
    issued_by: str
    buyer_id: int

class CustomerDocumentCreate(CustomerDocumentBase):
    pass

class CustomerDocumentUpdate(BaseModel):
    document_type: Optional[str] = None
    series_number: Optional[str] = None
    issue_date: Optional[date] = None
    issued_by: Optional[str] = None
    buyer_id: Optional[int] = None

class CustomerDocument(CustomerDocumentBase):
    document_id: int

    class Config:
        from_attributes = True

# Employee schemas
class EmployeeBase(BaseModel):
    salary: float
    position: str
    department: str
    name: str
    birth_date: datetime
    passport: str
    phone: str
    email: EmailStr

    @validator('salary')
    def salary_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Salary must be positive')
        return v

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeUpdate(BaseModel):
    salary: Optional[float] = None
    position: Optional[str] = None
    department: Optional[str] = None
    name: Optional[str] = None
    birth_date: Optional[datetime] = None
    passport: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class Employee(EmployeeBase):
    employee_id: int

    class Config:
        from_attributes = True

# Service schemas
class ServiceBase(BaseModel):
    name: str
    price: float
    warehouse_id: int

    @validator('price')
    def price_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Price must be positive')
        return v

class ServiceCreate(ServiceBase):
    pass

class ServiceUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    warehouse_id: Optional[int] = None

class Service(ServiceBase):
    service_id: int

    class Config:
        from_attributes = True

# Warehouse schemas
class WarehouseBase(BaseModel):
    quantity: int
    acceptance_date: date
    item_type: str
    name: str
    supplier_id: int

    @validator('quantity')
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Quantity must be positive')
        return v

class WarehouseCreate(WarehouseBase):
    pass

class WarehouseUpdate(BaseModel):
    quantity: Optional[int] = None
    acceptance_date: Optional[date] = None
    item_type: Optional[str] = None
    name: Optional[str] = None
    supplier_id: Optional[int] = None

class Warehouse(WarehouseBase):
    warehouse_id: int

    class Config:
        from_attributes = True

# Supplier schemas
class SupplierBase(BaseModel):
    supply_date: date
    total_amount: float
    inn: str
    address: str
    name: str
    passport: str
    phone: str
    birth_date: datetime
    email: EmailStr

    @validator('total_amount')
    def total_amount_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Total amount must be positive')
        return v

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    supply_date: Optional[date] = None
    total_amount: Optional[float] = None
    inn: Optional[str] = None
    address: Optional[str] = None
    name: Optional[str] = None
    passport: Optional[str] = None
    phone: Optional[str] = None
    birth_date: Optional[datetime] = None
    email: Optional[EmailStr] = None

class Supplier(SupplierBase):
    supplier_id: int

    class Config:
        from_attributes = True

# Car schemas
class CarBase(BaseModel):
    vin: str
    model: str
    release_year: date
    price: float
    body_type: str
    engine: str

    @validator('price')
    def price_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Price must be positive')
        return v

class CarCreate(CarBase):
    pass

class CarUpdate(BaseModel):
    vin: Optional[str] = None
    model: Optional[str] = None
    release_year: Optional[date] = None
    price: Optional[float] = None
    body_type: Optional[str] = None
    engine: Optional[str] = None

class Car(CarBase):
    car_id: int

    class Config:
        from_attributes = True

# Purchase schemas
class PurchaseBase(BaseModel):
    date: date
    amount: float
    payment_type: str
    trade_in: bool
    buyer_id: int
    employee_id: int
    service_id: int
    car_id: int

    @validator('amount')
    def amount_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Amount must be positive')
        return v

class PurchaseCreate(PurchaseBase):
    pass

class PurchaseUpdate(BaseModel):
    date: Optional[date] = None
    amount: Optional[float] = None
    payment_type: Optional[str] = None
    trade_in: Optional[bool] = None
    buyer_id: Optional[int] = None
    employee_id: Optional[int] = None
    service_id: Optional[int] = None
    car_id: Optional[int] = None

class Purchase(PurchaseBase):
    purchase_id: int

    class Config:
        from_attributes = True

# Subscription schemas
class SubscriptionBase(BaseModel):
    conclusion_date: date
    service_id: int
    additional_discount: int
    subscription_type: str
    cost: float
    purchase_id: int

class SubscriptionCreate(SubscriptionBase):
    pass

class SubscriptionUpdate(BaseModel):
    conclusion_date: Optional[date] = None
    service_id: Optional[int] = None
    additional_discount: Optional[int] = None
    subscription_type: Optional[str] = None
    cost: Optional[float] = None
    purchase_id: Optional[int] = None

class Subscription(SubscriptionBase):
    contract_id: UUID

    class Config:
        from_attributes = True

# Registration schemas
class RegistrationBase(BaseModel):
    registration_date: date
    term: date
    car_id: int

class RegistrationCreate(RegistrationBase):
    pass

class RegistrationUpdate(BaseModel):
    registration_date: Optional[date] = None
    term: Optional[date] = None
    car_id: Optional[int] = None

class Registration(RegistrationBase):
    registration_id: int

    class Config:
        from_attributes = True

# Insurance schemas
class InsuranceBase(BaseModel):
    insurance_type: str
    insurer: str
    date: date
    end_date: date
    car_id: int

class InsuranceCreate(InsuranceBase):
    pass

class InsuranceUpdate(BaseModel):
    insurance_type: Optional[str] = None
    insurer: Optional[str] = None
    date: Optional[date] = None
    end_date: Optional[date] = None
    car_id: Optional[int] = None

class Insurance(InsuranceBase):
    insurance_id: int

    class Config:
        from_attributes = True

# Response schemas with relationships
class BuyerWithDocuments(Buyer):
    documents: List[CustomerDocument] = []

class BuyerWithPurchases(Buyer):
    purchases: List[Purchase] = []

class EmployeeWithPurchases(Employee):
    purchases: List[Purchase] = []

class ServiceWithSubscriptions(Service):
    subscriptions: List[Subscription] = []

class WarehouseWithServices(Warehouse):
    services: List[Service] = []

class SupplierWithWarehouses(Supplier):
    warehouses: List[Warehouse] = []

class CarWithDetails(Car):
    registration: Optional[Registration] = None
    insurance: Optional[Insurance] = None
    purchases: List[Purchase] = []

class PurchaseWithDetails(Purchase):
    buyer: Optional[Buyer] = None
    employee: Optional[Employee] = None
    service: Optional[Service] = None
    car: Optional[Car] = None
    subscription: Optional[Subscription] = None