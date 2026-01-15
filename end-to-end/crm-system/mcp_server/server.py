"""
MCP Server for Customer Management System using FastMCP.

This module implements an MCP server with Streamable HTTP transport,
exposing customer management tools and resources.
"""

import json
from typing import Optional

from fastmcp import FastMCP
from customer_management import (
    CustomerManager,
    CustomerNotFoundError,
    CustomerValidationError,
    CustomerDatabaseError
)
from mcp_server.resources import (
    get_all_prompts,
    get_sample_data,
    get_api_documentation
)

# Initialize customer manager
customer_manager = CustomerManager()

# Initialize FastMCP Server for streamable HTTP
mcp = FastMCP("customer-management-server")


# ============================================================================
# MCP Resources
# ============================================================================

@mcp.resource("prompt://create-customer-guide")
def get_create_customer_guide() -> str:
    """Comprehensive guide for creating new customer records."""
    prompts = get_all_prompts()
    return prompts["create_customer_guide"]["content"]


@mcp.resource("prompt://search-best-practices")
def get_search_best_practices() -> str:
    """Best practices and tips for searching customers effectively."""
    prompts = get_all_prompts()
    return prompts["search_best_practices"]["content"]


@mcp.resource("prompt://customer-lifecycle")
def get_customer_lifecycle_guide() -> str:
    """Guide for managing customer lifecycle and status."""
    prompts = get_all_prompts()
    return prompts["customer_lifecycle"]["content"]


@mcp.resource("prompt://data-validation")
def get_data_validation_rules() -> str:
    """Data validation rules and requirements."""
    prompts = get_all_prompts()
    return prompts["data_validation"]["content"]


@mcp.resource("data://sample-customers")
def get_sample_customers() -> str:
    """Sample customer data for testing and reference."""
    return json.dumps(get_sample_data(), indent=2)


@mcp.resource("docs://api-documentation")
def get_api_docs() -> str:
    """Complete API documentation for customer management system."""
    return get_api_documentation()


# ============================================================================
# MCP Tools
# ============================================================================

@mcp.tool()
def create_customer(
    customer_name: str,
    email: Optional[str] = None,
    phone_number: Optional[str] = None,
    address: Optional[str] = None,
    credit_limit: int = 0,
    active_status: bool = True,
    remarks: Optional[str] = None,
    avatar_url: Optional[str] = None
) -> str:
    """
    Create a new customer record in the database.
    
    Args:
        customer_name: Customer full name (required)
        email: Customer email address
        phone_number: Customer phone number
        address: Customer physical address
        credit_limit: Credit limit in dollars (default: 0)
        active_status: Active status (default: true)
        remarks: Additional notes or remarks
        avatar_url: Profile picture URL
    
    Returns:
        JSON string with customer creation result
    """
    try:
        customer = customer_manager.create_customer(
            customer_name=customer_name,
            email=email,
            phone_number=phone_number,
            address=address,
            credit_limit=credit_limit,
            active_status=active_status,
            remarks=remarks,
            avatar_url=avatar_url
        )
        return json.dumps({
            "success": True,
            "customer_id": customer.customer_id,
            "message": f"Customer '{customer.customer_name}' created successfully"
        }, indent=2)
    except CustomerValidationError as e:
        return json.dumps({"error": "ValidationError", "message": str(e)})
    except CustomerDatabaseError as e:
        return json.dumps({"error": "DatabaseError", "message": str(e)})
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


@mcp.tool()
def get_customer(customer_id: str) -> str:
    """
    Retrieve a customer by their ID.
    
    Args:
        customer_id: Unique customer ID
    
    Returns:
        JSON string with customer details
    """
    try:
        customer = customer_manager.get_customer(customer_id)
        return json.dumps({
            "customer_id": customer.customer_id,
            "customer_name": customer.customer_name,
            "email": customer.email,
            "phone_number": customer.phone_number,
            "address": customer.address,
            "credit_limit": customer.credit_limit,
            "active_status": customer.active_status,
            "remarks": customer.remarks,
            "avatar_url": customer.avatar_url,
            "created_at": customer.created_at.isoformat() if customer.created_at else None,
            "updated_at": customer.updated_at.isoformat() if customer.updated_at else None
        }, indent=2)
    except CustomerNotFoundError as e:
        return json.dumps({"error": "CustomerNotFound", "message": str(e)})
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


@mcp.tool()
def update_customer(
    customer_id: str,
    customer_name: Optional[str] = None,
    email: Optional[str] = None,
    phone_number: Optional[str] = None,
    address: Optional[str] = None,
    credit_limit: Optional[int] = None,
    remarks: Optional[str] = None,
    avatar_url: Optional[str] = None
) -> str:
    """
    Update an existing customer's information.
    
    Args:
        customer_id: Customer ID to update
        customer_name: Updated full name
        email: Updated email address
        phone_number: Updated phone number
        address: Updated physical address
        credit_limit: Updated credit limit
        remarks: Updated remarks
        avatar_url: Updated avatar URL
    
    Returns:
        JSON string with update result
    """
    try:
        updates = {}
        if customer_name is not None:
            updates["customer_name"] = customer_name
        if email is not None:
            updates["email"] = email
        if phone_number is not None:
            updates["phone_number"] = phone_number
        if address is not None:
            updates["address"] = address
        if credit_limit is not None:
            updates["credit_limit"] = credit_limit
        if remarks is not None:
            updates["remarks"] = remarks
        if avatar_url is not None:
            updates["avatar_url"] = avatar_url
        
        customer = customer_manager.update_customer(customer_id, **updates)
        return json.dumps({
            "success": True,
            "customer_id": customer.customer_id,
            "message": f"Customer {customer_id} updated successfully"
        }, indent=2)
    except CustomerNotFoundError as e:
        return json.dumps({"error": "CustomerNotFound", "message": str(e)})
    except CustomerValidationError as e:
        return json.dumps({"error": "ValidationError", "message": str(e)})
    except CustomerDatabaseError as e:
        return json.dumps({"error": "DatabaseError", "message": str(e)})
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


@mcp.tool()
def activate_customer(customer_id: str) -> str:
    """
    Activate a customer account (set status to active).
    
    Args:
        customer_id: Customer ID to activate
    
    Returns:
        JSON string with activation result
    """
    try:
        customer = customer_manager.activate_customer(customer_id)
        return json.dumps({
            "success": True,
            "customer_id": customer.customer_id,
            "message": f"Customer {customer.customer_id} activated"
        }, indent=2)
    except CustomerNotFoundError as e:
        return json.dumps({"error": "CustomerNotFound", "message": str(e)})
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


@mcp.tool()
def deactivate_customer(customer_id: str) -> str:
    """
    Deactivate a customer account (set status to inactive).
    
    Args:
        customer_id: Customer ID to deactivate
    
    Returns:
        JSON string with deactivation result
    """
    try:
        customer = customer_manager.deactivate_customer(customer_id)
        return json.dumps({
            "success": True,
            "customer_id": customer.customer_id,
            "message": f"Customer {customer.customer_id} deactivated"
        }, indent=2)
    except CustomerNotFoundError as e:
        return json.dumps({"error": "CustomerNotFound", "message": str(e)})
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


@mcp.tool()
def search_customers(query: str) -> str:
    """
    Search for customers by name, email, or phone number.
    
    Args:
        query: Search query string
    
    Returns:
        JSON string with search results
    """
    try:
        customers = customer_manager.search_customers(query)
        results = [{
            "customer_id": c.customer_id,
            "customer_name": c.customer_name,
            "email": c.email,
            "phone_number": c.phone_number,
            "active_status": c.active_status
        } for c in customers]
        return json.dumps({
            "count": len(results),
            "customers": results
        }, indent=2)
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


@mcp.tool()
def list_all_customers() -> str:
    """
    List all customers in the database.
    
    Returns:
        JSON string with all customers
    """
    try:
        customers = customer_manager.list_all_customers()
        results = [{
            "customer_id": c.customer_id,
            "customer_name": c.customer_name,
            "email": c.email,
            "phone_number": c.phone_number,
            "active_status": c.active_status
        } for c in customers]
        return json.dumps({
            "count": len(results),
            "customers": results
        }, indent=2)
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


@mcp.tool()
def delete_customer(customer_id: str) -> str:
    """
    Delete a customer from the database (permanent).
    
    Args:
        customer_id: Customer ID to delete
    
    Returns:
        JSON string with deletion result
    """
    try:
        customer_manager.delete_customer(customer_id)
        return json.dumps({
            "success": True,
            "customer_id": customer_id,
            "message": f"Customer {customer_id} deleted successfully"
        }, indent=2)
    except CustomerNotFoundError as e:
        return json.dumps({"error": "CustomerNotFound", "message": str(e)})
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})


# Export MCP instance
__all__ = ["mcp"]
