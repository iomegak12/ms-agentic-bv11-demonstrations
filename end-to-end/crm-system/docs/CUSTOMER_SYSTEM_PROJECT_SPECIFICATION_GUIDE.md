# Customer Management System - Project Specification Guide

**Version:** 0.1.0  
**Author:** Ramkumar & Training Team  
**Date:** January 15, 2026  
**Python Version:** 3.12  
**Project Type:** FastMCP Server with SQLite Database

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [System Requirements](#system-requirements)
3. [Project Structure](#project-structure)
4. [Database Schema](#database-schema)
5. [Customer ID Generation](#customer-id-generation)
6. [CRUD Operations](#crud-operations)
7. [MCP Resources](#mcp-resources)
8. [Field Validation Rules](#field-validation-rules)
9. [Error Handling](#error-handling)
10. [Required Files](#required-files)
11. [Dependencies](#dependencies)
12. [Deployment Setup](#deployment-setup)
13. [Implementation Checklist](#implementation-checklist)

---

## 1. Project Overview

The Customer Management System is a Python-based FastMCP server that provides a complete customer relationship management solution. The system uses SQLite for data persistence and exposes customer management operations through the Model Context Protocol (MCP) with Streamable HTTP SSE transport.

**Key Features:**
- Auto-generated sequential customer IDs (CUST00001 format)
- Complete CRUD operations for customer records
- Multi-field customer search functionality
- Customer activation/deactivation management
- MCP resources for prompts, documentation, and sample data
- SSE (Server-Sent Events) protocol support for real-time updates
- Uvicorn-based HTTP server deployment

---

## 2. System Requirements

### Technical Requirements
- **Python Version:** 3.12
- **Framework:** FastMCP
- **Database:** SQLite 3
- **Web Server:** Uvicorn
- **Protocol:** Streamable HTTP with SSE support

### Package Dependencies
```
fastmcp>=0.5.0
uvicorn>=0.27.0
sqlalchemy>=2.0.0
pydantic>=2.5.0
python-dotenv>=1.0.0
```

---

## 3. Project Structure

```
crm-system/
├── db/                              # Database storage
│   └── customers.db                 # SQLite database file
├── docs/                            # Documentation
│   ├── API_DOCUMENTATION.md
│   └── CUSTOMER_SYSTEM_PROJECT_SPECIFICATION_GUIDE.md
├── mcp_server/                      # MCP server implementation
│   ├── __init__.py
│   ├── resources.py                 # MCP resources (prompts, docs, data)
│   └── server.py                    # Main MCP server with tools
├── models/                          # Database models
│   ├── __init__.py
│   ├── customer.py                  # Customer model/schema
│   └── database.py                  # Database connection & session
├── customer_management.py           # Business logic layer
├── start_server.py                  # Uvicorn startup script
├── requirements.txt                 # Production dependencies
├── .gitignore                       # Git ignore rules
├── README.md                        # Project documentation
├── CONTRIBUTING.md                  # Contribution guidelines
├── CHANGELOG.md                     # Version history
└── LICENSE                          # MIT License
```

---

## 4. Database Schema

### Customer Table

| Field Name      | Data Type      | Constraints                    | Description                          |
|----------------|----------------|--------------------------------|--------------------------------------|
| customer_id    | VARCHAR(10)    | PRIMARY KEY                    | Auto-generated (CUST00001 format)   |
| customer_name  | VARCHAR(255)   | NOT NULL                       | Full name of customer               |
| email          | VARCHAR(255)   | UNIQUE, NULLABLE               | Email address                       |
| phone_number   | VARCHAR(20)    | NULLABLE                       | Contact phone number                |
| address        | TEXT           | NULLABLE                       | Physical address                    |
| credit_limit   | INTEGER        | NOT NULL, DEFAULT 0            | Credit limit in dollars             |
| active_status  | BOOLEAN        | NOT NULL, DEFAULT TRUE         | Account active/inactive status      |
| remarks        | TEXT           | NULLABLE                       | Additional notes                    |
| avatar_url     | VARCHAR(500)   | NULLABLE                       | Profile picture URL (optional)      |
| created_at     | TIMESTAMP      | NOT NULL, DEFAULT CURRENT      | Record creation timestamp           |
| updated_at     | TIMESTAMP      | NOT NULL, DEFAULT CURRENT      | Last update timestamp               |

**Indexes:**
- Primary index on `customer_id`
- Index on `email` for faster searches
- Index on `customer_name` for search optimization

---

## 5. Customer ID Generation

### Format Specification
- **Pattern:** `CUST` + 5-digit zero-padded number
- **Examples:** CUST00001, CUST00002, CUST00099, CUST10000

### Generation Logic

```python
def generate_customer_id() -> str:
    """
    Generate sequential customer ID in CUST00001 format.
    
    Algorithm:
    1. Query database for the highest existing customer_id
    2. Extract numeric portion from the ID
    3. Increment by 1
    4. Format with zero-padding to 5 digits
    5. Prepend 'CUST' prefix
    
    Returns:
        str: Generated customer ID (e.g., 'CUST00001')
    """
    # Implementation required by students
    pass
```

**Edge Cases:**
- First customer: CUST00001
- After CUST99999: Continue to CUST100000 (6 digits)
- Database rollback: Ensure ID uniqueness with database constraints

---

## 6. CRUD Operations

### 6.1 Create Customer

**Operation:** `create_customer`

**Parameters:**
- `customer_name` (required): String
- `email` (optional): String
- `phone_number` (optional): String
- `address` (optional): String
- `credit_limit` (optional): Integer, default=0
- `active_status` (optional): Boolean, default=True
- `remarks` (optional): String
- `avatar_url` (optional): String

**Validation:**
- Customer name must not be empty
- Email must be valid format if provided
- Email must be unique in database
- Phone number must be valid format if provided
- Credit limit must be non-negative integer
- Avatar URL must be valid HTTP/HTTPS URL if provided

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer 'John Doe' created successfully"
}
```

---

### 6.2 Get Customer

**Operation:** `get_customer`

**Parameters:**
- `customer_id` (required): String

**Response:**
```json
{
  "customer_id": "CUST00001",
  "customer_name": "John Doe",
  "email": "john.doe@example.com",
  "phone_number": "+1-555-0123",
  "address": "123 Main St, New York, NY 10001",
  "credit_limit": 5000,
  "active_status": true,
  "remarks": "VIP customer",
  "avatar_url": "https://example.com/avatars/john.jpg",
  "created_at": "2026-01-15T10:30:00",
  "updated_at": "2026-01-15T10:30:00"
}
```

**Error Response:**
```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST99999' not found"
}
```

---

### 6.3 Update Customer

**Operation:** `update_customer`

**Parameters:**
- `customer_id` (required): String
- `customer_name` (optional): String
- `email` (optional): String
- `phone_number` (optional): String
- `address` (optional): String
- `credit_limit` (optional): Integer
- `remarks` (optional): String
- `avatar_url` (optional): String

**Note:** Only provided fields will be updated. The `updated_at` timestamp is automatically set.

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 updated successfully"
}
```

---

### 6.4 Delete Customer

**Operation:** `delete_customer`

**Parameters:**
- `customer_id` (required): String

**Note:** This is a permanent deletion. Consider implementing soft delete if required.

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 deleted successfully"
}
```

---

### 6.5 Activate Customer

**Operation:** `activate_customer`

**Parameters:**
- `customer_id` (required): String

**Description:** Sets `active_status` to `True` for the specified customer.

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 activated"
}
```

---

### 6.6 Deactivate Customer

**Operation:** `deactivate_customer`

**Parameters:**
- `customer_id` (required): String

**Description:** Sets `active_status` to `False` for the specified customer.

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 deactivated"
}
```

---

### 6.7 Search Customers

**Operation:** `search_customers`

**Parameters:**
- `query` (required): String

**Search Fields:**
- `customer_name` (case-insensitive partial match)
- `email` (case-insensitive partial match)
- `phone_number` (partial match)

**Algorithm:**
```sql
SELECT * FROM customers 
WHERE 
  LOWER(customer_name) LIKE '%query%' OR
  LOWER(email) LIKE '%query%' OR
  phone_number LIKE '%query%'
ORDER BY customer_name ASC
```

**Response:**
```json
{
  "count": 2,
  "customers": [
    {
      "customer_id": "CUST00001",
      "customer_name": "John Doe",
      "email": "john.doe@example.com",
      "phone_number": "+1-555-0123",
      "active_status": true
    },
    {
      "customer_id": "CUST00015",
      "customer_name": "Johnny Smith",
      "email": "johnny.s@example.com",
      "phone_number": "+1-555-0456",
      "active_status": true
    }
  ]
}
```

---

### 6.8 List All Customers

**Operation:** `list_all_customers`

**Parameters:** None

**Description:** Returns all customers in the database, ordered by customer_name.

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
    },
    // ... more customers
  ]
}
```

---

## 7. MCP Resources

MCP Resources provide contextual information, prompts, and documentation through the MCP protocol.

### 7.1 Resource: Create Customer Guide

**URI:** `prompt://create-customer-guide`

**Content:**
```
# Guide: Creating New Customer Records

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
```

---

### 7.2 Resource: Search Best Practices

**URI:** `prompt://search-best-practices`

**Content:**
```
# Best Practices for Customer Search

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
```

---

### 7.3 Resource: Customer Lifecycle Guide

**URI:** `prompt://customer-lifecycle`

**Content:**
```
# Customer Lifecycle Management Guide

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
```

---

### 7.4 Resource: Data Validation Rules

**URI:** `prompt://data-validation`

**Content:**
```
# Customer Data Validation Rules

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
- **Pattern:** `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`
- **Examples:** 
  - Valid: "user@example.com", "name.surname@company.co.uk"
  - Invalid: "user@", "@example.com", "user @example.com"

### Phone Number
- **Required:** No (optional)
- **Type:** String
- **Max Length:** 20 characters
- **Format:** International format preferred
- **Pattern:** `^\+?[0-9\s\-\(\)\.]+$`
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
- **Pattern:** `^https?://.*\.(jpg|jpeg|png|gif|webp)$`
- **Examples:**
  - Valid: "https://example.com/avatar.jpg"
  - Invalid: "ftp://example.com/image.jpg", "not-a-url"

### Customer ID
- **Auto-generated:** Yes
- **Format:** CUST + 5-digit number
- **Pattern:** `^CUST\d{5,}$`
- **Examples:** CUST00001, CUST00042, CUST10000

### Timestamps
- **Auto-managed:** Yes
- **Format:** ISO 8601
- **created_at:** Set on record creation
- **updated_at:** Updated on every modification

## Validation Implementation

```python
# Pseudo-code for validation

def validate_email(email: str) -> bool:
    if not email:
        return True  # Optional field
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone: str) -> bool:
    if not phone:
        return True  # Optional field
    pattern = r'^\+?[0-9\s\-\(\)\.]+$'
    return re.match(pattern, phone) is not None

def validate_credit_limit(limit: int) -> bool:
    return limit >= 0

def validate_avatar_url(url: str) -> bool:
    if not url:
        return True  # Optional field
    pattern = r'^https?://.*\.(jpg|jpeg|png|gif|webp)$'
    return re.match(pattern, url, re.IGNORECASE) is not None
```

## Error Messages

Provide clear, actionable error messages:

❌ Bad: "Invalid input"
✅ Good: "Email format is invalid. Expected format: user@example.com"

❌ Bad: "Validation failed"
✅ Good: "Phone number must contain only digits, spaces, and standard separators (+, -, (, ), .)"

❌ Bad: "Error"
✅ Good: "Credit limit cannot be negative. Please enter 0 or a positive number."
```

---

### 7.5 Resource: Sample Customer Data

**URI:** `data://sample-customers`

**Content (JSON):**
```json
[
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
    "active_status": true,
    "remarks": "Standard customer - monthly billing",
    "avatar_url": null,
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
    "active_status": false,
    "remarks": "Account temporarily suspended - pending payment review",
    "avatar_url": "https://example.com/avatars/catherine.jpg",
    "created_at": "2025-10-20T08:15:00Z",
    "updated_at": "2026-01-05T16:30:00Z"
  }
]
```

---

### 7.6 Resource: API Documentation

**URI:** `docs://api-documentation`

**Content:** Full API documentation in Markdown format covering all tools, resources, error codes, and usage examples. (Students should create comprehensive API documentation in `docs/API_DOCUMENTATION.md`)

---

## 8. Field Validation Rules

### Implementation Requirements

Create a validation module or use Pydantic models for validation:

```python
# Example using Pydantic (recommended)
from pydantic import BaseModel, EmailStr, Field, field_validator
import re

class CustomerCreate(BaseModel):
    customer_name: str = Field(min_length=1, max_length=255)
    email: EmailStr | None = None
    phone_number: str | None = Field(None, max_length=20)
    address: str | None = Field(None, max_length=1000)
    credit_limit: int = Field(default=0, ge=0)
    active_status: bool = True
    remarks: str | None = Field(None, max_length=2000)
    avatar_url: str | None = Field(None, max_length=500)
    
    @field_validator('phone_number')
    def validate_phone(cls, v):
        if v is None:
            return v
        pattern = r'^\+?[0-9\s\-\(\)\.]+$'
        if not re.match(pattern, v):
            raise ValueError('Invalid phone number format')
        return v
    
    @field_validator('avatar_url')
    def validate_avatar_url(cls, v):
        if v is None:
            return v
        pattern = r'^https?://.*\.(jpg|jpeg|png|gif|webp)$'
        if not re.match(pattern, v, re.IGNORECASE):
            raise ValueError('Avatar URL must be HTTP/HTTPS and end with image extension')
        return v
```

---

## 9. Error Handling

### Custom Exception Classes

Implement the following exception hierarchy:

```python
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
```

### Error Response Format

All errors should return JSON in this format:

```json
{
  "error": "ErrorType",
  "message": "Detailed error message"
}
```

### Error Handling Examples

```python
# In MCP tool functions
@mcp.tool()
def create_customer(...) -> str:
    try:
        # Business logic
        customer = customer_manager.create_customer(...)
        return json.dumps({"success": True, ...})
    except CustomerValidationError as e:
        return json.dumps({"error": "ValidationError", "message": str(e)})
    except CustomerDatabaseError as e:
        return json.dumps({"error": "DatabaseError", "message": str(e)})
    except Exception as e:
        return json.dumps({"error": "UnexpectedError", "message": str(e)})
```

---

## 10. Required Files

### 10.1 README.md

**Location:** `crm-system/README.md`

**Required Sections:**
- Project Title and Description
- Features
- Prerequisites (Python 3.12, etc.)
- Installation Instructions
- Database Setup
- Running the Server
- API Usage Examples
- MCP Resources List
- Project Structure
- Contributing
- License
- Authors

**Template Structure:**
```markdown
# Customer Management System

FastMCP-based customer relationship management system with SQLite database.

## Features
- Auto-generated customer IDs (CUST00001 format)
- Complete CRUD operations
- Multi-field search capability
- Customer activation/deactivation
- MCP resources for prompts and documentation
- SSE protocol support

## Prerequisites
- Python 3.12+
- pip package manager

## Installation
[Step-by-step installation instructions]

## Usage
[How to run the server and use the API]

## License
MIT License - see LICENSE file
```

---

### 10.2 CONTRIBUTING.md

**Location:** `crm-system/CONTRIBUTING.md`

**Required Content:**
- Contributing guidelines
- Code style requirements
- Pull request process
- Testing requirements
- Main contributors: Ramkumar and Training Team

**Template Structure:**
```markdown
# Contributing to Customer Management System

## Main Contributors
- **Ramkumar** - Project Lead
- **Training Team** - Development & Support

## How to Contribute
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Code Style
- Follow PEP 8 guidelines
- Use type hints
- Document all functions
- Write descriptive commit messages

## Pull Request Process
[Detailed PR process]
```

---

### 10.3 CHANGELOG.md

**Location:** `crm-system/CHANGELOG.md`

**Required Content:**
- Version history
- Initial version: 0.1.0
- Changes per version

**Template:**
```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-01-15

### Added
- Initial release of Customer Management System
- FastMCP server implementation with SQLite database
- Auto-generated customer IDs (CUST00001 format)
- CRUD operations: create, read, update, delete
- Customer search across name, email, and phone fields
- Customer activation/deactivation functionality
- MCP resources for prompts and documentation
- Sample customer data resource
- Streamable HTTP SSE protocol support
- Uvicorn deployment setup
- Comprehensive field validation
- Custom exception handling
- API documentation
- Project documentation (README, CONTRIBUTING)

### Database Schema
- Customer table with 11 fields
- Auto-generated customer_id primary key
- Timestamp tracking (created_at, updated_at)
- Email uniqueness constraint

### Dependencies
- fastmcp >= 0.5.0
- uvicorn >= 0.27.0
- sqlalchemy >= 2.0.0
- pydantic >= 2.5.0
- python-dotenv >= 1.0.0
```

---

### 10.4 LICENSE

**Location:** `crm-system/LICENSE`

**License Type:** MIT License

**Template:**
```
MIT License

Copyright (c) 2026 Ramkumar & Training Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

### 10.5 .gitignore

**Location:** `crm-system/.gitignore`

**Required Patterns:**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
*.egg-info/
dist/
build/

# Database
db/*.db
db/*.sqlite
db/*.sqlite3
*.db-journal

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Environment
.env
.env.local

# Logs
*.log
logs/

# Testing
.pytest_cache/
.coverage
htmlcov/

# MCP
.mcp/
```

---

## 11. Dependencies

### requirements.txt

**Location:** `crm-system/requirements.txt`

**Content:**
```
# FastMCP Framework
fastmcp>=0.5.0

# Web Server
uvicorn>=0.27.0
uvicorn[standard]>=0.27.0

# Database
sqlalchemy>=2.0.0
alembic>=1.13.0

# Data Validation
pydantic>=2.5.0
pydantic[email]>=2.5.0

# Environment Management
python-dotenv>=1.0.0

# Utilities
python-multipart>=0.0.6
```

### Installation Command
```bash
pip install -r requirements.txt
```

---

## 12. Deployment Setup

### 12.1 Uvicorn Server Configuration

**File:** `start_server.py`

**Required Features:**
- FastMCP server initialization
- Uvicorn configuration
- Host: 0.0.0.0 (accessible from network)
- Port: 8000 (configurable)
- SSE transport enabled
- Auto-reload for development

**Implementation Template:**
```python
#!/usr/bin/env python3
"""
Uvicorn server startup script for Customer Management MCP Server.
"""

import uvicorn
from mcp_server.server import mcp

def main():
    """Start the FastMCP server with Uvicorn."""
    
    # Server configuration
    config = {
        "host": "0.0.0.0",      # Listen on all interfaces
        "port": 8000,            # Default port
        "reload": True,          # Auto-reload on code changes (dev mode)
        "log_level": "info",     # Logging level
    }
    
    print("=" * 60)
    print("Customer Management MCP Server")
    print("=" * 60)
    print(f"Server URL: http://{config['host']}:{config['port']}")
    print(f"SSE Endpoint: http://{config['host']}:{config['port']}/sse")
    print(f"Auto-reload: {config['reload']}")
    print("=" * 60)
    
    # Run server
    uvicorn.run(
        "mcp_server.server:mcp",
        **config
    )

if __name__ == "__main__":
    main()
```

### 12.2 Running the Server

**Development Mode:**
```bash
# From crm-system directory
python start_server.py
```

**Production Mode:**
```bash
# Disable auto-reload for production
uvicorn mcp_server.server:mcp --host 0.0.0.0 --port 8000 --workers 4
```

**Testing the Server:**
```bash
# Check server is running
curl http://localhost:8000/sse

# Expected: SSE event stream connection
```

### 12.3 Environment Configuration

**File:** `.env` (optional)

```
# Server Configuration
HOST=0.0.0.0
PORT=8000
RELOAD=True

# Database Configuration
DATABASE_URL=sqlite:///db/customers.db

# Logging
LOG_LEVEL=INFO
```

---

## 13. Implementation Checklist

Use this checklist to track implementation progress:

### Phase 1: Project Setup
- [ ] Create project folder structure
- [ ] Create `.gitignore` file
- [ ] Create `README.md` file
- [ ] Create `CONTRIBUTING.md` file
- [ ] Create `CHANGELOG.md` file (version 0.1.0)
- [ ] Create `LICENSE` file (MIT)
- [ ] Create `requirements.txt` file
- [ ] Create `db/` directory

### Phase 2: Database Models
- [ ] Create `models/__init__.py`
- [ ] Create `models/database.py` (SQLAlchemy setup)
- [ ] Create `models/customer.py` (Customer model)
- [ ] Implement customer_id auto-generation (CUST00001 format)
- [ ] Add created_at and updated_at timestamps
- [ ] Test database initialization

### Phase 3: Business Logic
- [ ] Create `customer_management.py`
- [ ] Implement `CustomerManager` class
- [ ] Implement `create_customer()` method
- [ ] Implement `get_customer()` method
- [ ] Implement `update_customer()` method
- [ ] Implement `delete_customer()` method
- [ ] Implement `activate_customer()` method
- [ ] Implement `deactivate_customer()` method
- [ ] Implement `search_customers()` method
- [ ] Implement `list_all_customers()` method
- [ ] Add custom exception classes
- [ ] Add field validation

### Phase 4: MCP Resources
- [ ] Create `mcp_server/__init__.py`
- [ ] Create `mcp_server/resources.py`
- [ ] Implement `get_all_prompts()` function
- [ ] Create create-customer-guide prompt
- [ ] Create search-best-practices prompt
- [ ] Create customer-lifecycle prompt
- [ ] Create data-validation prompt
- [ ] Implement `get_sample_data()` function (3 records)
- [ ] Implement `get_api_documentation()` function

### Phase 5: MCP Server
- [ ] Create `mcp_server/server.py`
- [ ] Initialize FastMCP server
- [ ] Register MCP resources (6 resources)
- [ ] Implement `create_customer` tool
- [ ] Implement `get_customer` tool
- [ ] Implement `update_customer` tool
- [ ] Implement `delete_customer` tool
- [ ] Implement `activate_customer` tool
- [ ] Implement `deactivate_customer` tool
- [ ] Implement `search_customers` tool
- [ ] Implement `list_all_customers` tool
- [ ] Add error handling to all tools

### Phase 6: Server Deployment
- [ ] Create `start_server.py`
- [ ] Configure Uvicorn settings
- [ ] Test server startup
- [ ] Test SSE endpoint
- [ ] Verify all tools are accessible

### Phase 7: Documentation
- [ ] Create `docs/` directory
- [ ] Create `docs/API_DOCUMENTATION.md`
- [ ] Document all API endpoints
- [ ] Document all MCP resources
- [ ] Add usage examples
- [ ] Add error code reference

### Phase 8: Testing & Validation
- [ ] Test database initialization
- [ ] Test customer creation
- [ ] Test customer retrieval
- [ ] Test customer updates
- [ ] Test customer deletion
- [ ] Test activation/deactivation
- [ ] Test search functionality
- [ ] Test list all customers
- [ ] Test field validation
- [ ] Test error handling
- [ ] Test edge cases (empty database, invalid IDs, etc.)

### Phase 9: Final Review
- [ ] Code quality review
- [ ] Documentation completeness
- [ ] All files present
- [ ] Database schema correct
- [ ] Customer ID format verified (CUST00001)
- [ ] All 8 CRUD operations working
- [ ] All 6 MCP resources accessible
- [ ] Server deployable with Uvicorn
- [ ] README instructions clear

---

## Appendix A: File Template Examples

### Customer Model Template (`models/customer.py`)

```python
from sqlalchemy import Column, String, Integer, Boolean, Text, DateTime
from sqlalchemy.sql import func
from models.database import Base

class Customer(Base):
    """Customer database model."""
    
    __tablename__ = "customers"
    
    customer_id = Column(String(10), primary_key=True)
    customer_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=True)
    phone_number = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    credit_limit = Column(Integer, nullable=False, default=0)
    active_status = Column(Boolean, nullable=False, default=True)
    remarks = Column(Text, nullable=True)
    avatar_url = Column(String(500), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    def __repr__(self):
        return f"<Customer(id={self.customer_id}, name={self.customer_name})>"
```

---

## Appendix B: Customer ID Generation Algorithm

**Detailed Implementation Guide:**

```python
def generate_customer_id(session) -> str:
    """
    Generate next sequential customer ID.
    
    Steps:
    1. Query for maximum customer_id from database
    2. If no customers exist, return "CUST00001"
    3. Extract numeric portion (e.g., "CUST00042" -> "00042")
    4. Convert to integer and increment (42 -> 43)
    5. Format with zero-padding to 5 digits (43 -> "00043")
    6. Prepend "CUST" prefix ("CUST00043")
    7. Return generated ID
    
    Args:
        session: SQLAlchemy database session
    
    Returns:
        str: Generated customer ID
    
    Example Flow:
        Database has: CUST00001, CUST00002, CUST00003
        Query returns: "CUST00003" (maximum)
        Extract: "00003"
        Convert: 3
        Increment: 4
        Format: "00004"
        Return: "CUST00004"
    """
    # Implementation by students
    pass
```

---

## Appendix C: Testing Scenarios

### Scenario 1: First Customer Creation
```
Action: Create first customer
Expected: customer_id = "CUST00001"
Verify: Database has 1 record
```

### Scenario 2: Sequential ID Generation
```
Action: Create 3 customers
Expected: CUST00001, CUST00002, CUST00003
Verify: IDs are sequential
```

### Scenario 3: Email Uniqueness
```
Action: Create customer with existing email
Expected: CustomerValidationError
Verify: Second customer not created
```

### Scenario 4: Search Multi-field
```
Action: Search for "john"
Expected: Match customers named John, johnny, john@email.com
Verify: Case-insensitive, partial match
```

### Scenario 5: Activation Toggle
```
Action: Deactivate then reactivate customer
Expected: active_status changes from true -> false -> true
Verify: updated_at timestamp changes
```

---

## End of Specification Guide

**Document Version:** 1.0  
**Last Updated:** January 15, 2026  
**Maintained By:** Ramkumar & Training Team

---

**Note to Students:**

This specification guide provides complete requirements for building the Customer Management System. Follow each section carefully, implement all requirements, and use the checklist to track progress. The system should match the reference implementation in functionality while following this exact specification for structure and features.

Good luck with your implementation!
