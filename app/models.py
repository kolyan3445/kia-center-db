from sqlalchemy import Column, String, Integer, DateTime, Date, Numeric, SmallInteger, Text, ForeignKey, CheckConstraint, Boolean, Sequence
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Buyer(Base):
    __tablename__ = 'Buyer'
    __table_args__ = {'schema': 'kia'}

    buyer_id = Column(Integer, primary_key=True, autoincrement=True)
    personal_discount_percent = Column(Integer, nullable=False)  # Персональная скидка (%)
    name = Column(String(50), nullable=False)  # Имя
    birth_date = Column(DateTime, nullable=False)  # Дата рождения
    phone = Column(String(50), nullable=False)  # Телефон
    email = Column(String(50), nullable=False, unique=True)  # Email

    # Relationships
    documents = relationship("CustomerDocument", back_populates="buyer")
    purchases = relationship("Purchase", back_populates="buyer")


class CustomerDocument(Base):
    __tablename__ = 'CustomerDocument'
    __table_args__ = {'schema': 'kia'}

    document_id = Column(Integer, primary_key=True, autoincrement=True)
    document_type = Column(String(50), nullable=False)  # Тип документа
    series_number = Column(String(50), nullable=False)  # Серия и номер
    issue_date = Column(Date, nullable=False)  # Дата выдачи
    issued_by = Column(String(100), nullable=False)  # Кем выдан
    buyer_id = Column(Integer, ForeignKey('kia.Buyer.buyer_id'), nullable=False)

    # Relationships
    buyer = relationship("Buyer", back_populates="documents")


class Employee(Base):
    __tablename__ = 'Employee'
    __table_args__ = {'schema': 'kia'}

    employee_id = Column(Integer, primary_key=True, autoincrement=True)
    salary = Column(Numeric(10, 2), nullable=False)  # Зарплата
    position = Column(String(50), nullable=False)  # Должность
    department = Column(String(50), nullable=False)  # Отдел
    name = Column(String(50), nullable=False)  # Имя
    birth_date = Column(DateTime, nullable=False)  # Дата рождения
    passport = Column(String(50), nullable=False, unique=True)  # Паспорт
    phone = Column(String(50), nullable=False)  # Телефон
    email = Column(String(50), nullable=False, unique=True)  # Email

    # Relationships
    purchases = relationship("Purchase", back_populates="employee")


class Service(Base):
    __tablename__ = 'Service'
    __table_args__ = {'schema': 'kia'}

    service_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)  # Название
    price = Column(Numeric(10, 2), nullable=False)  # Цена
    warehouse_id = Column(Integer, ForeignKey('kia.Warehouse.warehouse_id'), nullable=False)

    # Relationships
    warehouse = relationship("Warehouse", back_populates="services")
    purchases = relationship("Purchase", back_populates="service")
    subscriptions = relationship("Subscription", back_populates="service")


class Warehouse(Base):
    __tablename__ = 'Warehouse'
    __table_args__ = {'schema': 'kia'}

    warehouse_id = Column(Integer, primary_key=True, autoincrement=True)
    quantity = Column(Integer, nullable=False)  # Количество
    acceptance_date = Column(Date, nullable=False)  # Дата принятия
    item_type = Column(String(50), nullable=False)  # Тип предмета
    name = Column(String(50), nullable=False)  # Название
    supplier_id = Column(Integer, ForeignKey('kia.Supplier.supplier_id'), nullable=False)

    # Relationships
    supplier = relationship("Supplier", back_populates="warehouses")
    services = relationship("Service", back_populates="warehouse")


class Supplier(Base):
    __tablename__ = 'Supplier'
    __table_args__ = {'schema': 'kia'}

    supplier_id = Column(Integer, primary_key=True, autoincrement=True)
    supply_date = Column(Date, nullable=False)  # Дата поставки
    total_amount = Column(Numeric(10, 2), nullable=False)  # Общая сумма
    inn = Column(String(50), nullable=False, unique=True)  # ИНН
    address = Column(String(50), nullable=False)  # Адрес
    name = Column(String(50), nullable=False)  # Имя
    passport = Column(String(50), nullable=False, unique=True)  # Паспорт
    phone = Column(String(50), nullable=False)  # Телефон
    birth_date = Column(DateTime, nullable=False)  # Дата рождения
    email = Column(String(50), nullable=False, unique=True)  # Email

    # Relationships
    warehouses = relationship("Warehouse", back_populates="supplier")


class Car(Base):
    __tablename__ = 'Car'
    __table_args__ = {'schema': 'kia'}
    car_id = Column(Integer, primary_key=True, autoincrement=True)

    vin = Column(String(50), nullable=False, unique=True)  # VIN
    model = Column(String(50), nullable=False)  # Модель
    release_year = Column(Date, nullable=False)  # Год выпуска
    price = Column(Numeric(10, 2), nullable=False)  # Цена
    body_type = Column(String(50), nullable=False)  # Вид кузова
    engine = Column(String(50), nullable=False)  # Двигатель

    # Relationships
    purchases = relationship("Purchase", back_populates="car")
    registration = relationship("Registration", back_populates="car", uselist=False)
    insurance = relationship("Insurance", back_populates="car", uselist=False)


class Purchase(Base):
    __tablename__ = 'Purchase'
    __table_args__ = {'schema': 'kia'}

    purchase_id = Column(Integer, primary_key=True, autoincrement=True)
    date = Column(Date, nullable=False)  # Дата
    amount = Column(Numeric(10, 2), nullable=False)  # Сумма
    payment_type = Column(String(50), nullable=False)  # Вид оплаты
    trade_in = Column(Boolean, nullable=False)  # Trade-in
    buyer_id = Column(Integer, ForeignKey('kia.Buyer.buyer_id'), nullable=False)
    employee_id = Column(Integer, ForeignKey('kia.Employee.employee_id'), nullable=False)
    service_id = Column(Integer, ForeignKey('kia.Service.service_id'), nullable=True)
    car_id = Column(Integer, ForeignKey('kia.Car.car_id'), nullable=False)

    # Relationships
    buyer = relationship("Buyer", back_populates="purchases")
    employee = relationship("Employee", back_populates="purchases")
    service = relationship("Service", back_populates="purchases")
    car = relationship("Car", back_populates="purchases")
    subscription = relationship("Subscription", back_populates="purchase", uselist=False)


class Subscription(Base):
    __tablename__ = 'Subscription'
    __table_args__ = {'schema': 'kia'}

    contract_id = Column(UUID(as_uuid=True), primary_key=True, server_default=func.gen_random_uuid())  # ИД договора
    conclusion_date = Column(Date, nullable=False)  # Дата заключения
    service_id = Column(Integer, ForeignKey('kia.Service.service_id'), nullable=False)
    additional_discount = Column(Integer, nullable=False)  # Дополнительная скидка
    subscription_type = Column(String(1), nullable=False)  # Тип подписки (CHAR)
    cost = Column(Numeric(10, 2), nullable=False)  # Стоимость
    purchase_id = Column(Integer, ForeignKey('kia.Purchase.purchase_id'), nullable=False)

    # Relationships
    service = relationship("Service", back_populates="subscriptions")
    purchase = relationship("Purchase", back_populates="subscription")


class Registration(Base):
    __tablename__ = 'Registration'
    __table_args__ = {'schema': 'kia'}

    registration_id = Column(Integer, primary_key=True, autoincrement=True)
    registration_date = Column(Date, nullable=False)  # Дата регистрации
    term = Column(Date, nullable=False)  # Срок
    car_id = Column(Integer, ForeignKey('kia.Car.car_id'), nullable=False)

    # Relationships
    car = relationship("Car", back_populates="registration")


class Insurance(Base):
    __tablename__ = 'Insurance'
    __table_args__ = {'schema': 'kia'}

    insurance_id = Column(Integer, primary_key=True, autoincrement=True)
    insurance_type = Column(String(50), nullable=False)  # Вид страхования
    insurer = Column(String(50), nullable=False)  # Страхователь
    date = Column(Date, nullable=False)  # Дата
    end_date = Column(Date, nullable=False)  # Дата окончания
    car_id = Column(Integer, ForeignKey('kia.Car.car_id'), nullable=False)

    # Relationships
    car = relationship("Car", back_populates="insurance")