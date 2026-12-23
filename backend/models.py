from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class DemoCustomer(Base):
    __tablename__ = "demo_customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    is_demo = Column(Boolean, default=True, nullable=False)
    analyses = relationship(
        "DemoAnalysis",
        back_populates="customer",
        cascade="all, delete-orphan",
        order_by="DemoAnalysis.created_at",
    )


class DemoAnalysis(Base):
    __tablename__ = "demo_analyses"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("demo_customers.id"), nullable=False)
    credit_score = Column(Integer, nullable=False)
    credit_limit = Column(Float, nullable=False)
    outstanding_balance = Column(Float, nullable=False)
    missed_payments = Column(Integer, default=0)
    credit_age = Column(Float, default=0)
    credit_enquiries = Column(Integer, default=0)
    utilization = Column(Float, nullable=False)
    health_status = Column(String(40), nullable=False)
    created_at = Column(DateTime, nullable=False)

    customer = relationship("DemoCustomer", back_populates="analyses")


class CreditAnalysis(Base):
    __tablename__ = "credit_analyses"

    id = Column(Integer, primary_key=True, index=True)
    credit_score = Column(Integer, nullable=False)
    credit_limit = Column(Float, nullable=False)
    outstanding_balance = Column(Float, nullable=False)
    missed_payments = Column(Integer, default=0)
    credit_age = Column(Float, default=0)
    credit_enquiries = Column(Integer, default=0)
    utilization = Column(Float, nullable=False)
    health_status = Column(String(40), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
