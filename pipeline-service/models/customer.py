from sqlalchemy import VARCHAR, Column, String, Date, DECIMAL, TIMESTAMP, Text
from database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(VARCHAR(50), primary_key=True)
    first_name = Column(VARCHAR(100), nullable=False)
    last_name = Column(VARCHAR(100), nullable=False)
    email = Column(VARCHAR(255), nullable=False)
    phone = Column(VARCHAR(20))
    address = Column(Text())
    date_of_birth = Column(Date())
    account_balance = Column(DECIMAL(15, 2))
    created_at = Column(TIMESTAMP())