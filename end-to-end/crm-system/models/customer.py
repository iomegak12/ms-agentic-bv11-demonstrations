"""
Customer database model for Customer Management System.
"""

from sqlalchemy import Column, String, Integer, Boolean, Text, DateTime, Index
from sqlalchemy.sql import func
from models.database import Base


class Customer(Base):
    """Customer database model."""
    
    __tablename__ = "customers"
    
    # Primary key
    customer_id = Column(String(10), primary_key=True)
    
    # Customer information
    customer_name = Column(String(255), nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=True, index=True)
    phone_number = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    
    # Business fields
    credit_limit = Column(Integer, nullable=False, default=0)
    active_status = Column(Boolean, nullable=False, default=True)
    remarks = Column(Text, nullable=True)
    avatar_url = Column(String(500), nullable=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<Customer(id={self.customer_id}, name={self.customer_name}, active={self.active_status})>"
    
    def to_dict(self):
        """Convert customer object to dictionary."""
        return {
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "email": self.email,
            "phone_number": self.phone_number,
            "address": self.address,
            "credit_limit": self.credit_limit,
            "active_status": self.active_status,
            "remarks": self.remarks,
            "avatar_url": self.avatar_url,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }
