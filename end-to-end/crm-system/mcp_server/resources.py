"""
MCP Resources for Customer Management System.

This module provides MCP resources including prompts, sample data,
and API documentation.
"""

import json


def get_all_prompts():
    """
    Get all prompt resources for customer management.
    
    Returns:
        dict: Dictionary of all prompts
    """
    return {
        "create_customer_guide": {
            "uri": "prompt://create-customer-guide",
            "name": "Create Customer Guide",
            "content": """# Guide: Creating New Customer Records

This guide provides comprehensive instructions for creating customer records
in the Customer Management System.

## Required Information
- Customer Name: Full legal name (required)

## Optional Information
- Email: Valid email address (must be unique)
- Phone Number: Contact number with country code
- Address: Full postal address
- Credit Limit: Maximum credit in dollars (default: 0)
- Status: Active or Inactive (default: Active)
- Remarks: Additional notes or special instructions
- Avatar URL: Profile picture URL

## Best Practices

1. **Name Entry**
   - Use full legal names for accuracy
   - Verify spelling with customer
   - Format: "First Middle Last" or "First Last"

2. **Email Validation**
   - Ensure email is active and monitored
   - Check for typos (common: .com vs .co)
   - One email per customer account

3. **Phone Numbers**
   - Include country code (e.g., +1 for US)
   - Format: +1-555-0123 or +44-20-1234-5678
   - Verify number is correct for contact

4. **Credit Limits**
   - Start conservative for new customers
   - Review customer history before increases
   - Document approval for limits over $10,000

5. **Initial Status**
   - New customers: Active by default
   - Pre-registered: Can be created as Inactive
   - Activate after verification complete

## Validation Errors

Common errors and solutions:
- "Email already exists": Use different email or update existing customer
- "Invalid email format": Check for spaces, missing @, invalid domain
- "Invalid phone format": Ensure country code and proper formatting
- "Negative credit limit": Credit limit must be 0 or positive

## Example Creation

Input:
{
  "customer_name": "Jane Smith",
  "email": "jane.smith@example.com",
  "phone_number": "+1-555-0199",
  "address": "456 Oak Ave, Boston, MA 02101",
  "credit_limit": 3000,
  "active_status": true,
  "remarks": "Referred by John Doe"
}

Result: Customer CUST00042 created successfully
"""
        },
        "search_best_practices": {
            "uri": "prompt://search-best-practices",
            "name": "Search Best Practices",
            "content": """# Best Practices for Customer Search

## Search Capabilities

The customer search function supports multi-field searching across:
- Customer names (partial, case-insensitive)
- Email addresses (partial, case-insensitive)
- Phone numbers (partial match)

## Search Tips

1. **Name Search**
   - Partial names work: "john" finds "John Doe" and "Johnny Smith"
   - Case doesn't matter: "SMITH" = "smith" = "Smith"
   - Search by first or last name

2. **Email Search**
   - Search by domain: "@example.com" finds all example.com customers
   - Search by username: "john" finds john@anywhere.com
   - Partial emails work: "john.doe" matches john.doe@example.com

3. **Phone Search**
   - Search by area code: "555" finds all 555 numbers
   - Search by full or partial number
   - Country codes work: "+1" finds all US/Canada numbers

4. **Optimization**
   - Use specific terms for faster results
   - Shorter queries return more results
   - Combine with filters for precision

## Search Strategies

**Finding by Name:**
- Try last name first (more unique)
- If common name, add more letters
- Use middle name or initial if known

**Finding by Contact:**
- Email domain for business customers
- Area code for regional searches
- Last 4 digits of phone for verification

**Troubleshooting:**
- No results: Check spelling
- Too many results: Be more specific
- Wrong results: Verify search term

## Examples

| Search Query | Matches |
|--------------|---------|
| "john"       | John Doe, Johnny Smith, john@email.com |
| "@gmail"     | All Gmail email addresses |
| "555-0123"   | Exact phone match |
| "boston"     | All Boston addresses (if in name/email) |
"""
        },
        "customer_lifecycle": {
            "uri": "prompt://customer-lifecycle",
            "name": "Customer Lifecycle Guide",
            "content": """# Customer Lifecycle Management Guide

## Customer States

### Active Status
- Can place orders and receive services
- Credit limit is enforced
- Full system access
- Default state for new customers

### Inactive Status
- Cannot place new orders
- Existing orders may be fulfilled
- Account preserved for history
- Can be reactivated anytime

## Status Transitions

### New Customer → Active
1. Create customer record
2. Verify contact information
3. Set initial credit limit
4. Customer is active by default

### Active → Inactive
**Reasons for deactivation:**
- Customer request
- Credit limit violations
- Fraudulent activity
- Business closure
- Extended inactivity (policy-dependent)

**Process:**
1. Resolve outstanding transactions
2. Document deactivation reason in remarks
3. Use deactivate_customer operation
4. Notify customer (if appropriate)

### Inactive → Active
**Reactivation requirements:**
- Resolve previous issues
- Update contact information
- Review and set credit limit
- Use activate_customer operation

### Active/Inactive → Deleted
**Permanent deletion criteria:**
- No transaction history
- Customer consent obtained
- Legal retention period expired
- Data privacy request (GDPR, etc.)

**Warning:** Deletion is permanent and irreversible!

## Best Practices

1. **Deactivate vs Delete**
   - Prefer deactivation for most cases
   - Preserve history for business analysis
   - Delete only when legally required

2. **Documentation**
   - Always update remarks field
   - Record reason for status changes
   - Note date and authorized person

3. **Communication**
   - Notify customers of status changes
   - Explain reactivation process
   - Provide support contact

## Status Monitoring

Regular review schedule:
- Weekly: New customer verifications
- Monthly: Inactive account review
- Quarterly: Reactivation opportunities
- Annually: Deletion candidate review
"""
        },
        "data_validation": {
            "uri": "prompt://data-validation",
            "name": "Data Validation Rules",
            "content": """# Customer Data Validation Rules

## Field Validation Specifications

### Customer Name
- **Required:** Yes
- **Type:** String
- **Min Length:** 1 character
- **Max Length:** 255 characters
- **Pattern:** Unicode letters, spaces, hyphens, apostrophes
- **Example:** "John O'Brien", "María García-López"

### Email Address
- **Required:** No (optional)
- **Type:** String
- **Format:** valid@email.format
- **Max Length:** 255 characters
- **Unique:** Yes (no duplicates allowed)
- **Pattern:** `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$`
- **Examples:** 
  - Valid: "user@example.com", "name.surname@company.co.uk"
  - Invalid: "user@", "@example.com", "user @example.com"

### Phone Number
- **Required:** No (optional)
- **Type:** String
- **Max Length:** 20 characters
- **Format:** International format preferred
- **Pattern:** `^\\+?[0-9\\s\\-\\(\\)\\.]+$`
- **Examples:**
  - Valid: "+1-555-0123", "+44 20 1234 5678", "(555) 012-3456"
  - Invalid: "555.CALL", "1-800-FLOWERS"

### Address
- **Required:** No (optional)
- **Type:** Text
- **Max Length:** 1000 characters
- **Format:** Free text
- **Best Practice:** Include street, city, state/province, postal code, country

### Credit Limit
- **Required:** Yes (default: 0)
- **Type:** Integer
- **Min Value:** 0
- **Max Value:** 999999999
- **Currency:** USD (dollars)
- **Example:** 5000 (represents $5,000)

### Active Status
- **Required:** Yes (default: true)
- **Type:** Boolean
- **Values:** true (active) or false (inactive)

### Remarks
- **Required:** No (optional)
- **Type:** Text
- **Max Length:** 2000 characters
- **Format:** Free text
- **Use:** Internal notes, special instructions, history

### Avatar URL
- **Required:** No (optional)
- **Type:** String
- **Max Length:** 500 characters
- **Pattern:** `^https?://.*\\.(jpg|jpeg|png|gif|webp)$`
- **Examples:**
  - Valid: "https://example.com/avatar.jpg"
  - Invalid: "ftp://example.com/image.jpg", "not-a-url"

### Customer ID
- **Auto-generated:** Yes
- **Format:** CUST + 5-digit number
- **Pattern:** `^CUST\\d{5,}$`
- **Examples:** CUST00001, CUST00042, CUST10000

### Timestamps
- **Auto-managed:** Yes
- **Format:** ISO 8601
- **created_at:** Set on record creation
- **updated_at:** Updated on every modification

## Error Messages

Provide clear, actionable error messages:

❌ Bad: "Invalid input"
✅ Good: "Email format is invalid. Expected format: user@example.com"

❌ Bad: "Validation failed"
✅ Good: "Phone number must contain only digits, spaces, and standard separators (+, -, (, ), .)"

❌ Bad: "Error"
✅ Good: "Credit limit cannot be negative. Please enter 0 or a positive number."
"""
        }
    }


def get_sample_data():
    """
    Get sample customer data for testing and reference.
    
    Returns:
        list: List of sample customer dictionaries
    """
    return [
        {
            "customer_id": "CUST00001",
            "customer_name": "Alice Johnson",
            "email": "alice.johnson@techcorp.com",
            "phone_number": "+1-555-0101",
            "address": "123 Innovation Drive, San Francisco, CA 94105",
            "credit_limit": 10000,
            "active_status": True,
            "remarks": "Enterprise customer - VIP support tier",
            "avatar_url": "https://example.com/avatars/alice.jpg",
            "created_at": "2025-11-15T09:30:00Z",
            "updated_at": "2026-01-10T14:22:00Z"
        },
        {
            "customer_id": "CUST00002",
            "customer_name": "Bob Martinez",
            "email": "bob.martinez@startup.io",
            "phone_number": "+1-555-0202",
            "address": "456 Startup Lane, Austin, TX 78701",
            "credit_limit": 5000,
            "active_status": True,
            "remarks": "Standard customer - monthly billing",
            "avatar_url": None,
            "created_at": "2025-12-01T11:45:00Z",
            "updated_at": "2025-12-01T11:45:00Z"
        },
        {
            "customer_id": "CUST00003",
            "customer_name": "Catherine Lee",
            "email": "catherine.lee@consulting.com",
            "phone_number": "+44-20-7123-4567",
            "address": "789 Business Park, London, UK, EC1A 1BB",
            "credit_limit": 15000,
            "active_status": False,
            "remarks": "Account temporarily suspended - pending payment review",
            "avatar_url": "https://example.com/avatars/catherine.jpg",
            "created_at": "2025-10-20T08:15:00Z",
            "updated_at": "2026-01-05T16:30:00Z"
        }
    ]


def get_api_documentation():
    """
    Get complete API documentation for customer management system.
    
    Returns:
        str: API documentation in Markdown format
    """
    return """# Customer Management System - API Documentation

## Overview

The Customer Management System provides a comprehensive REST API through the Model Context Protocol (MCP) for managing customer records. All operations support Streamable HTTP with SSE protocol.

**Base URL:** `http://localhost:8000`  
**SSE Endpoint:** `http://localhost:8000/sse`  
**Protocol:** MCP over HTTP with Server-Sent Events

---

## MCP Tools (Operations)

### 1. create_customer

Create a new customer record in the database.

**Parameters:**
- `customer_name` (string, required): Customer full name
- `email` (string, optional): Email address (must be unique)
- `phone_number` (string, optional): Phone number
- `address` (string, optional): Physical address
- `credit_limit` (integer, optional): Credit limit in dollars (default: 0)
- `active_status` (boolean, optional): Active status (default: true)
- `remarks` (string, optional): Additional notes
- `avatar_url` (string, optional): Profile picture URL

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer 'Alice Johnson' created successfully"
}
```

---

### 2. get_customer

Retrieve a customer by their ID.

**Parameters:**
- `customer_id` (string, required): Unique customer ID

**Response:**
```json
{
  "customer_id": "CUST00001",
  "customer_name": "Alice Johnson",
  "email": "alice.johnson@techcorp.com",
  "phone_number": "+1-555-0101",
  "address": "123 Innovation Drive, San Francisco, CA 94105",
  "credit_limit": 10000,
  "active_status": true,
  "remarks": "Enterprise customer - VIP support tier",
  "avatar_url": "https://example.com/avatars/alice.jpg",
  "created_at": "2025-11-15T09:30:00",
  "updated_at": "2026-01-10T14:22:00"
}
```

---

### 3. update_customer

Update an existing customer's information.

**Parameters:**
- `customer_id` (string, required): Customer ID to update
- `customer_name` (string, optional): Updated name
- `email` (string, optional): Updated email
- `phone_number` (string, optional): Updated phone
- `address` (string, optional): Updated address
- `credit_limit` (integer, optional): Updated credit limit
- `remarks` (string, optional): Updated remarks
- `avatar_url` (string, optional): Updated avatar URL

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 updated successfully"
}
```

---

### 4. delete_customer

Permanently delete a customer from the database.

**Parameters:**
- `customer_id` (string, required): Customer ID to delete

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 deleted successfully"
}
```

---

### 5. activate_customer

Activate a customer account (set status to active).

**Parameters:**
- `customer_id` (string, required): Customer ID to activate

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 activated"
}
```

---

### 6. deactivate_customer

Deactivate a customer account (set status to inactive).

**Parameters:**
- `customer_id` (string, required): Customer ID to deactivate

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 deactivated"
}
```

---

### 7. search_customers

Search for customers by name, email, or phone number.

**Parameters:**
- `query` (string, required): Search query string

**Response:**
```json
{
  "count": 2,
  "customers": [
    {
      "customer_id": "CUST00001",
      "customer_name": "Alice Johnson",
      "email": "alice.johnson@techcorp.com",
      "phone_number": "+1-555-0101",
      "active_status": true
    },
    {
      "customer_id": "CUST00015",
      "customer_name": "Alicia Martinez",
      "email": "alicia@example.com",
      "phone_number": "+1-555-0456",
      "active_status": true
    }
  ]
}
```

---

### 8. list_all_customers

List all customers in the database.

**Parameters:** None

**Response:**
```json
{
  "count": 25,
  "customers": [
    {
      "customer_id": "CUST00001",
      "customer_name": "Alice Johnson",
      "email": "alice@example.com",
      "phone_number": "+1-555-0001",
      "active_status": true
    }
  ]
}
```

---

## MCP Resources

### 1. prompt://create-customer-guide
Comprehensive guide for creating new customer records with best practices.

### 2. prompt://search-best-practices
Best practices and tips for searching customers effectively.

### 3. prompt://customer-lifecycle
Guide for managing customer lifecycle and status transitions.

### 4. prompt://data-validation
Data validation rules and requirements for all fields.

### 5. data://sample-customers
Sample customer data (3 records) for testing and reference.

### 6. docs://api-documentation
Complete API documentation (this document).

---

## Error Codes

| Error Type | Description |
|------------|-------------|
| CustomerNotFound | Customer with specified ID not found |
| ValidationError | Input data validation failed |
| DatabaseError | Database operation failed |
| UnexpectedError | Unexpected error occurred |

**Error Response Format:**
```json
{
  "error": "ErrorType",
  "message": "Detailed error message"
}
```

---

## Examples

### Creating a Customer
```json
{
  "tool": "create_customer",
  "parameters": {
    "customer_name": "John Doe",
    "email": "john.doe@example.com",
    "phone_number": "+1-555-0199",
    "credit_limit": 5000
  }
}
```

### Searching Customers
```json
{
  "tool": "search_customers",
  "parameters": {
    "query": "john"
  }
}
```

---

**Version:** 0.1.0  
**Last Updated:** January 15, 2026
"""


__all__ = ["get_all_prompts", "get_sample_data", "get_api_documentation"]
