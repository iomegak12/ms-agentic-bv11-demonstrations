"""
Customer Management Business Logic Layer.

This module provides the CustomerManager class with all CRUD operations
and custom exception handling for customer management.
"""

import re
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from pydantic import BaseModel, EmailStr, Field, field_validator, ValidationError as PydanticValidationError

from models import Customer, SessionLocal, init_db


# ============================================================================
# Custom Exceptions
# ============================================================================

class CustomerError(Exception):
    """Base exception for customer management errors."""
    pass


class CustomerNotFoundError(CustomerError):
    """Raised when customer is not found in database."""
    pass


class CustomerValidationError(CustomerError):
    """Raised when customer data validation fails."""
    pass


class CustomerDatabaseError(CustomerError):
    """Raised when database operations fail."""
    pass


# ============================================================================
# Validation Models
# ============================================================================

class CustomerCreate(BaseModel):
    """Validation model for creating customers."""
    
    customer_name: str = Field(min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=1000)
    credit_limit: int = Field(default=0, ge=0)
    active_status: bool = True
    remarks: Optional[str] = Field(None, max_length=2000)
    avatar_url: Optional[str] = Field(None, max_length=500)
    
    @field_validator('phone_number')
    @classmethod
    def validate_phone(cls, v):
        if v is None:
            return v
        pattern = r'^\+?[0-9\s\-\(\)\.]+$'
        if not re.match(pattern, v):
            raise ValueError('Invalid phone number format. Must contain only digits, spaces, and separators (+, -, (, ), .)')
        return v
    
    @field_validator('avatar_url')
    @classmethod
    def validate_avatar_url(cls, v):
        if v is None:
            return v
        pattern = r'^https?://.*\.(jpg|jpeg|png|gif|webp)$'
        if not re.match(pattern, v, re.IGNORECASE):
            raise ValueError('Avatar URL must be HTTP/HTTPS and end with image extension (.jpg, .jpeg, .png, .gif, .webp)')
        return v


class CustomerUpdate(BaseModel):
    """Validation model for updating customers."""
    
    customer_name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=1000)
    credit_limit: Optional[int] = Field(None, ge=0)
    remarks: Optional[str] = Field(None, max_length=2000)
    avatar_url: Optional[str] = Field(None, max_length=500)
    
    @field_validator('phone_number')
    @classmethod
    def validate_phone(cls, v):
        if v is None:
            return v
        pattern = r'^\+?[0-9\s\-\(\)\.]+$'
        if not re.match(pattern, v):
            raise ValueError('Invalid phone number format. Must contain only digits, spaces, and separators (+, -, (, ), .)')
        return v
    
    @field_validator('avatar_url')
    @classmethod
    def validate_avatar_url(cls, v):
        if v is None:
            return v
        pattern = r'^https?://.*\.(jpg|jpeg|png|gif|webp)$'
        if not re.match(pattern, v, re.IGNORECASE):
            raise ValueError('Avatar URL must be HTTP/HTTPS and end with image extension (.jpg, .jpeg, .png, .gif, .webp)')
        return v


# ============================================================================
# Customer Manager
# ============================================================================

class CustomerManager:
    """Main class for managing customer operations."""
    
    def __init__(self):
        """Initialize customer manager and database."""
        init_db()
    
    def _generate_customer_id(self, session: Session) -> str:
        """
        Generate sequential customer ID in CUST00001 format.
        
        Algorithm:
        1. Query database for the highest existing customer_id
        2. If no customers exist, return "CUST00001"
        3. Extract numeric portion from the ID
        4. Convert to integer and increment
        5. Format with zero-padding to 5 digits minimum
        6. Prepend 'CUST' prefix
        
        Args:
            session: SQLAlchemy database session
        
        Returns:
            str: Generated customer ID (e.g., 'CUST00001')
        """
        # Get the maximum customer_id
        max_customer = session.query(func.max(Customer.customer_id)).scalar()
        
        if not max_customer:
            # No customers exist, start with CUST00001
            return "CUST00001"
        
        # Extract numeric portion (e.g., "CUST00042" -> "00042")
        numeric_part = max_customer[4:]  # Remove "CUST" prefix
        
        # Convert to integer and increment
        next_number = int(numeric_part) + 1
        
        # Format with zero-padding to at least 5 digits
        formatted_number = f"{next_number:05d}"
        
        # Return with CUST prefix
        return f"CUST{formatted_number}"
    
    def create_customer(
        self,
        customer_name: str,
        email: Optional[str] = None,
        phone_number: Optional[str] = None,
        address: Optional[str] = None,
        credit_limit: int = 0,
        active_status: bool = True,
        remarks: Optional[str] = None,
        avatar_url: Optional[str] = None
    ) -> Customer:
        """
        Create a new customer record.
        
        Args:
            customer_name: Customer full name (required)
            email: Customer email address
            phone_number: Customer phone number
            address: Customer physical address
            credit_limit: Credit limit in dollars (default: 0)
            active_status: Active status (default: True)
            remarks: Additional notes or remarks
            avatar_url: Profile picture URL
        
        Returns:
            Customer: Created customer object
        
        Raises:
            CustomerValidationError: If validation fails
            CustomerDatabaseError: If database operation fails
        """
        session = SessionLocal()
        try:
            # Validate input data
            try:
                customer_data = CustomerCreate(
                    customer_name=customer_name,
                    email=email,
                    phone_number=phone_number,
                    address=address,
                    credit_limit=credit_limit,
                    active_status=active_status,
                    remarks=remarks,
                    avatar_url=avatar_url
                )
            except PydanticValidationError as e:
                raise CustomerValidationError(str(e))
            
            # Check email uniqueness if provided
            if email:
                existing = session.query(Customer).filter(Customer.email == email).first()
                if existing:
                    raise CustomerValidationError(f"Email '{email}' already exists")
            
            # Generate customer ID
            customer_id = self._generate_customer_id(session)
            
            # Create customer record
            customer = Customer(
                customer_id=customer_id,
                customer_name=customer_data.customer_name,
                email=customer_data.email,
                phone_number=customer_data.phone_number,
                address=customer_data.address,
                credit_limit=customer_data.credit_limit,
                active_status=customer_data.active_status,
                remarks=customer_data.remarks,
                avatar_url=customer_data.avatar_url
            )
            
            session.add(customer)
            session.commit()
            session.refresh(customer)
            
            return customer
            
        except CustomerValidationError:
            session.rollback()
            raise
        except Exception as e:
            session.rollback()
            raise CustomerDatabaseError(f"Failed to create customer: {str(e)}")
        finally:
            session.close()
    
    def get_customer(self, customer_id: str) -> Customer:
        """
        Retrieve a customer by their ID.
        
        Args:
            customer_id: Unique customer ID
        
        Returns:
            Customer: Customer object
        
        Raises:
            CustomerNotFoundError: If customer not found
        """
        session = SessionLocal()
        try:
            customer = session.query(Customer).filter(Customer.customer_id == customer_id).first()
            if not customer:
                raise CustomerNotFoundError(f"Customer with ID '{customer_id}' not found")
            return customer
        finally:
            session.close()
    
    def update_customer(self, customer_id: str, **kwargs) -> Customer:
        """
        Update an existing customer's information.
        
        Args:
            customer_id: Customer ID to update
            **kwargs: Fields to update
        
        Returns:
            Customer: Updated customer object
        
        Raises:
            CustomerNotFoundError: If customer not found
            CustomerValidationError: If validation fails
            CustomerDatabaseError: If database operation fails
        """
        session = SessionLocal()
        try:
            # Get existing customer
            customer = session.query(Customer).filter(Customer.customer_id == customer_id).first()
            if not customer:
                raise CustomerNotFoundError(f"Customer with ID '{customer_id}' not found")
            
            # Validate update data
            try:
                update_data = CustomerUpdate(**kwargs)
            except PydanticValidationError as e:
                raise CustomerValidationError(str(e))
            
            # Check email uniqueness if being updated
            if 'email' in kwargs and kwargs['email']:
                existing = session.query(Customer).filter(
                    Customer.email == kwargs['email'],
                    Customer.customer_id != customer_id
                ).first()
                if existing:
                    raise CustomerValidationError(f"Email '{kwargs['email']}' already exists")
            
            # Update fields
            update_dict = update_data.model_dump(exclude_unset=True)
            for key, value in update_dict.items():
                setattr(customer, key, value)
            
            session.commit()
            session.refresh(customer)
            
            return customer
            
        except (CustomerNotFoundError, CustomerValidationError):
            session.rollback()
            raise
        except Exception as e:
            session.rollback()
            raise CustomerDatabaseError(f"Failed to update customer: {str(e)}")
        finally:
            session.close()
    
    def delete_customer(self, customer_id: str) -> None:
        """
        Delete a customer from the database (permanent).
        
        Args:
            customer_id: Customer ID to delete
        
        Raises:
            CustomerNotFoundError: If customer not found
            CustomerDatabaseError: If database operation fails
        """
        session = SessionLocal()
        try:
            customer = session.query(Customer).filter(Customer.customer_id == customer_id).first()
            if not customer:
                raise CustomerNotFoundError(f"Customer with ID '{customer_id}' not found")
            
            session.delete(customer)
            session.commit()
            
        except CustomerNotFoundError:
            session.rollback()
            raise
        except Exception as e:
            session.rollback()
            raise CustomerDatabaseError(f"Failed to delete customer: {str(e)}")
        finally:
            session.close()
    
    def activate_customer(self, customer_id: str) -> Customer:
        """
        Activate a customer account (set status to active).
        
        Args:
            customer_id: Customer ID to activate
        
        Returns:
            Customer: Updated customer object
        
        Raises:
            CustomerNotFoundError: If customer not found
        """
        session = SessionLocal()
        try:
            customer = session.query(Customer).filter(Customer.customer_id == customer_id).first()
            if not customer:
                raise CustomerNotFoundError(f"Customer with ID '{customer_id}' not found")
            
            customer.active_status = True
            session.commit()
            session.refresh(customer)
            
            return customer
            
        except CustomerNotFoundError:
            session.rollback()
            raise
        except Exception as e:
            session.rollback()
            raise CustomerDatabaseError(f"Failed to activate customer: {str(e)}")
        finally:
            session.close()
    
    def deactivate_customer(self, customer_id: str) -> Customer:
        """
        Deactivate a customer account (set status to inactive).
        
        Args:
            customer_id: Customer ID to deactivate
        
        Returns:
            Customer: Updated customer object
        
        Raises:
            CustomerNotFoundError: If customer not found
        """
        session = SessionLocal()
        try:
            customer = session.query(Customer).filter(Customer.customer_id == customer_id).first()
            if not customer:
                raise CustomerNotFoundError(f"Customer with ID '{customer_id}' not found")
            
            customer.active_status = False
            session.commit()
            session.refresh(customer)
            
            return customer
            
        except CustomerNotFoundError:
            session.rollback()
            raise
        except Exception as e:
            session.rollback()
            raise CustomerDatabaseError(f"Failed to deactivate customer: {str(e)}")
        finally:
            session.close()
    
    def search_customers(self, query: str) -> List[Customer]:
        """
        Search for customers by name, email, or phone number.
        
        Args:
            query: Search query string
        
        Returns:
            List[Customer]: List of matching customers
        """
        session = SessionLocal()
        try:
            search_pattern = f"%{query}%"
            customers = session.query(Customer).filter(
                or_(
                    Customer.customer_name.ilike(search_pattern),
                    Customer.email.ilike(search_pattern),
                    Customer.phone_number.like(search_pattern)
                )
            ).order_by(Customer.customer_name).all()
            
            return customers
            
        finally:
            session.close()
    
    def list_all_customers(self) -> List[Customer]:
        """
        List all customers in the database.
        
        Returns:
            List[Customer]: List of all customers ordered by name
        """
        session = SessionLocal()
        try:
            customers = session.query(Customer).order_by(Customer.customer_name).all()
            return customers
        finally:
            session.close()
