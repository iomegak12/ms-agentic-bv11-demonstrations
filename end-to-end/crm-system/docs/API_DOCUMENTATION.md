# Customer Management System - API Documentation

**Version:** 0.1.0  
**Last Updated:** January 15, 2026  
**Base URL:** `http://localhost:8000`  
**SSE Endpoint:** `http://localhost:8000/sse`  
**Protocol:** MCP over HTTP with Server-Sent Events

---

## Table of Contents

1. [Overview](#overview)
2. [Getting Started](#getting-started)
3. [MCP Tools (Operations)](#mcp-tools-operations)
4. [MCP Resources](#mcp-resources)
5. [Error Handling](#error-handling)
6. [Data Models](#data-models)
7. [Examples](#examples)

---

## Overview

The Customer Management System exposes a complete customer relationship management API through the Model Context Protocol (MCP). The API provides:

- **8 Customer Management Tools** for CRUD operations
- **6 MCP Resources** for guidance and documentation
- **Streamable HTTP SSE** for real-time updates
- **Comprehensive Validation** for all inputs
- **Structured Error Responses** for debugging

### Key Features

- Auto-generated customer IDs (CUST00001 format)
- Multi-field search capability
- Customer lifecycle management (activate/deactivate)
- Data validation with clear error messages
- Sample data and comprehensive guides

---

## Getting Started

### Starting the Server

```bash
# Development mode (auto-reload)
python start_server.py

# Production mode
uvicorn mcp_server.server:mcp --host 0.0.0.0 --port 8000 --workers 4
```

### Testing Connection

```bash
curl http://localhost:8000/sse
```

Expected response: SSE event stream connection

---

## MCP Tools (Operations)

### 1. create_customer

Create a new customer record in the database.

**Tool Name:** `create_customer`

**Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| customer_name | string | Yes | - | Customer full name |
| email | string | No | null | Email address (must be unique) |
| phone_number | string | No | null | Phone number (international format) |
| address | string | No | null | Physical address |
| credit_limit | integer | No | 0 | Credit limit in dollars |
| active_status | boolean | No | true | Active status |
| remarks | string | No | null | Additional notes |
| avatar_url | string | No | null | Profile picture URL |

**Validation:**
- `customer_name`: 1-255 characters, required
- `email`: Valid email format, unique in database
- `phone_number`: Pattern `^\+?[0-9\s\-\(\)\.]+$`
- `credit_limit`: Non-negative integer
- `avatar_url`: HTTP/HTTPS URL ending in .jpg, .jpeg, .png, .gif, or .webp

**Success Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer 'Alice Johnson' created successfully"
}
```

**Error Response:**
```json
{
  "error": "ValidationError",
  "message": "Email 'alice@example.com' already exists"
}
```

---

### 2. get_customer

Retrieve a customer by their unique ID.

**Tool Name:** `get_customer`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| customer_id | string | Yes | Unique customer ID (e.g., CUST00001) |

**Success Response:**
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

**Error Response:**
```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST99999' not found"
}
```

---

### 3. update_customer

Update an existing customer's information.

**Tool Name:** `update_customer`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| customer_id | string | Yes | Customer ID to update |
| customer_name | string | No | Updated full name |
| email | string | No | Updated email address |
| phone_number | string | No | Updated phone number |
| address | string | No | Updated physical address |
| credit_limit | integer | No | Updated credit limit |
| remarks | string | No | Updated remarks |
| avatar_url | string | No | Updated avatar URL |

**Note:** Only provided fields will be updated. The `updated_at` timestamp is automatically set.

**Success Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 updated successfully"
}
```

**Error Response:**
```json
{
  "error": "ValidationError",
  "message": "Email 'john@example.com' already exists"
}
```

---

### 4. delete_customer

Permanently delete a customer from the database.

**Tool Name:** `delete_customer`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| customer_id | string | Yes | Customer ID to delete |

**Warning:** This operation is permanent and cannot be undone.

**Success Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 deleted successfully"
}
```

**Error Response:**
```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST00001' not found"
}
```

---

### 5. activate_customer

Activate a customer account (set status to active).

**Tool Name:** `activate_customer`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| customer_id | string | Yes | Customer ID to activate |

**Success Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 activated"
}
```

**Error Response:**
```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST00001' not found"
}
```

---

### 6. deactivate_customer

Deactivate a customer account (set status to inactive).

**Tool Name:** `deactivate_customer`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| customer_id | string | Yes | Customer ID to deactivate |

**Success Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 deactivated"
}
```

**Error Response:**
```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST00001' not found"
}
```

---

### 7. search_customers

Search for customers by name, email, or phone number.

**Tool Name:** `search_customers`

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| query | string | Yes | Search query string |

**Search Behavior:**
- **Case-insensitive** search
- **Partial matching** supported
- Searches across: customer_name, email, phone_number
- Results ordered alphabetically by customer_name

**Success Response:**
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

**Search Examples:**

| Query | Matches |
|-------|---------|
| "john" | John Doe, Johnny Smith, john@email.com |
| "@gmail.com" | All Gmail addresses |
| "555" | All phone numbers containing 555 |
| "alice" | Alice Johnson, Alicia Martinez, alice@... |

---

### 8. list_all_customers

List all customers in the database.

**Tool Name:** `list_all_customers`

**Parameters:** None

**Success Response:**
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
    {
      "customer_id": "CUST00002",
      "customer_name": "Bob Martinez",
      "email": "bob@example.com",
      "phone_number": "+1-555-0002",
      "active_status": true
    }
    // ... more customers
  ]
}
```

**Note:** Customers are ordered alphabetically by customer_name.

---

## MCP Resources

### 1. prompt://create-customer-guide

Comprehensive guide for creating new customer records with best practices.

**URI:** `prompt://create-customer-guide`

**Content Includes:**
- Required vs. optional information
- Best practices for data entry
- Common validation errors and solutions
- Example customer creation

---

### 2. prompt://search-best-practices

Best practices and tips for searching customers effectively.

**URI:** `prompt://search-best-practices`

**Content Includes:**
- Multi-field search capabilities
- Search optimization tips
- Search strategies by field type
- Troubleshooting guide
- Example search queries

---

### 3. prompt://customer-lifecycle

Guide for managing customer lifecycle and status transitions.

**URI:** `prompt://customer-lifecycle`

**Content Includes:**
- Customer state definitions (Active/Inactive)
- Status transition processes
- Best practices for lifecycle management
- Deactivate vs. delete guidance
- Status monitoring schedule

---

### 4. prompt://data-validation

Data validation rules and requirements for all fields.

**URI:** `prompt://data-validation`

**Content Includes:**
- Field-by-field validation specifications
- Validation patterns and regex
- Valid/invalid examples
- Error message guidelines
- Implementation pseudocode

---

### 5. data://sample-customers

Sample customer data for testing and reference (3 records).

**URI:** `data://sample-customers`

**Returns:** JSON array with 3 sample customer records including:
- Enterprise customer (Alice Johnson)
- Standard customer (Bob Martinez)
- Inactive customer (Catherine Lee)

---

### 6. docs://api-documentation

Complete API documentation (this document).

**URI:** `docs://api-documentation`

**Returns:** Full API documentation in Markdown format

---

## Error Handling

### Error Response Format

All errors return JSON with consistent structure:

```json
{
  "error": "ErrorType",
  "message": "Detailed error message"
}
```

### Error Types

| Error Type | HTTP Context | Description |
|------------|--------------|-------------|
| CustomerNotFound | 404-like | Customer with specified ID not found |
| ValidationError | 400-like | Input data validation failed |
| DatabaseError | 500-like | Database operation failed |
| UnexpectedError | 500-like | Unexpected error occurred |

### Common Error Scenarios

#### Email Already Exists
```json
{
  "error": "ValidationError",
  "message": "Email 'alice@example.com' already exists"
}
```

#### Invalid Email Format
```json
{
  "error": "ValidationError",
  "message": "1 validation error for CustomerCreate\nemail\n  value is not a valid email address"
}
```

#### Customer Not Found
```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST99999' not found"
}
```

#### Invalid Phone Number
```json
{
  "error": "ValidationError",
  "message": "Invalid phone number format. Must contain only digits, spaces, and separators (+, -, (, ), .)"
}
```

#### Negative Credit Limit
```json
{
  "error": "ValidationError",
  "message": "1 validation error for CustomerCreate\ncredit_limit\n  Input should be greater than or equal to 0"
}
```

---

## Data Models

### Customer Model

```json
{
  "customer_id": "string (CUST00001 format)",
  "customer_name": "string (1-255 chars, required)",
  "email": "string (email format, unique, optional)",
  "phone_number": "string (max 20 chars, optional)",
  "address": "string (max 1000 chars, optional)",
  "credit_limit": "integer (>= 0, default: 0)",
  "active_status": "boolean (default: true)",
  "remarks": "string (max 2000 chars, optional)",
  "avatar_url": "string (HTTP/HTTPS URL, optional)",
  "created_at": "ISO 8601 timestamp (auto-generated)",
  "updated_at": "ISO 8601 timestamp (auto-updated)"
}
```

### Field Constraints

#### customer_id
- **Format:** `CUST` + 5-digit zero-padded number
- **Auto-generated:** Yes
- **Examples:** CUST00001, CUST00042, CUST10000
- **Pattern:** `^CUST\d{5,}$`

#### customer_name
- **Required:** Yes
- **Min Length:** 1 character
- **Max Length:** 255 characters
- **Pattern:** Unicode letters, spaces, hyphens, apostrophes

#### email
- **Required:** No
- **Format:** Standard email format
- **Unique:** Yes (no duplicates)
- **Max Length:** 255 characters
- **Pattern:** `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`

#### phone_number
- **Required:** No
- **Max Length:** 20 characters
- **Format:** International format preferred
- **Pattern:** `^\+?[0-9\s\-\(\)\.]+$`
- **Examples:** +1-555-0123, (555) 012-3456, +44 20 1234 5678

#### address
- **Required:** No
- **Type:** Text
- **Max Length:** 1000 characters

#### credit_limit
- **Required:** Yes (default: 0)
- **Type:** Integer
- **Min Value:** 0
- **Currency:** USD (dollars)

#### active_status
- **Required:** Yes (default: true)
- **Type:** Boolean
- **Values:** true (active) or false (inactive)

#### remarks
- **Required:** No
- **Type:** Text
- **Max Length:** 2000 characters

#### avatar_url
- **Required:** No
- **Max Length:** 500 characters
- **Pattern:** `^https?://.*\.(jpg|jpeg|png|gif|webp)$`
- **Supported:** HTTP, HTTPS protocols
- **Extensions:** .jpg, .jpeg, .png, .gif, .webp

#### Timestamps
- **created_at:** Auto-set on creation
- **updated_at:** Auto-updated on modification
- **Format:** ISO 8601 (e.g., "2026-01-15T10:30:00")

---

## Examples

### Example 1: Creating a Customer

**Request:**
```json
{
  "tool": "create_customer",
  "parameters": {
    "customer_name": "John Doe",
    "email": "john.doe@example.com",
    "phone_number": "+1-555-0199",
    "address": "123 Main Street, New York, NY 10001",
    "credit_limit": 5000,
    "active_status": true,
    "remarks": "New customer from referral program",
    "avatar_url": "https://example.com/avatars/john-doe.jpg"
  }
}
```

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer 'John Doe' created successfully"
}
```

---

### Example 2: Searching for Customers

**Request:**
```json
{
  "tool": "search_customers",
  "parameters": {
    "query": "john"
  }
}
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
      "phone_number": "+1-555-0199",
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

### Example 3: Updating a Customer

**Request:**
```json
{
  "tool": "update_customer",
  "parameters": {
    "customer_id": "CUST00001",
    "credit_limit": 7500,
    "remarks": "Credit limit increased due to payment history"
  }
}
```

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 updated successfully"
}
```

---

### Example 4: Retrieving a Customer

**Request:**
```json
{
  "tool": "get_customer",
  "parameters": {
    "customer_id": "CUST00001"
  }
}
```

**Response:**
```json
{
  "customer_id": "CUST00001",
  "customer_name": "John Doe",
  "email": "john.doe@example.com",
  "phone_number": "+1-555-0199",
  "address": "123 Main Street, New York, NY 10001",
  "credit_limit": 7500,
  "active_status": true,
  "remarks": "Credit limit increased due to payment history",
  "avatar_url": "https://example.com/avatars/john-doe.jpg",
  "created_at": "2026-01-15T10:30:00",
  "updated_at": "2026-01-15T14:45:00"
}
```

---

### Example 5: Deactivating a Customer

**Request:**
```json
{
  "tool": "deactivate_customer",
  "parameters": {
    "customer_id": "CUST00001"
  }
}
```

**Response:**
```json
{
  "success": true,
  "customer_id": "CUST00001",
  "message": "Customer CUST00001 deactivated"
}
```

---

### Example 6: Listing All Customers

**Request:**
```json
{
  "tool": "list_all_customers",
  "parameters": {}
}
```

**Response:**
```json
{
  "count": 3,
  "customers": [
    {
      "customer_id": "CUST00001",
      "customer_name": "Alice Johnson",
      "email": "alice@example.com",
      "phone_number": "+1-555-0001",
      "active_status": true
    },
    {
      "customer_id": "CUST00002",
      "customer_name": "Bob Martinez",
      "email": "bob@example.com",
      "phone_number": "+1-555-0002",
      "active_status": true
    },
    {
      "customer_id": "CUST00003",
      "customer_name": "Catherine Lee",
      "email": "catherine@example.com",
      "phone_number": "+44-20-7123-4567",
      "active_status": false
    }
  ]
}
```

---

### Example 7: Error - Customer Not Found

**Request:**
```json
{
  "tool": "get_customer",
  "parameters": {
    "customer_id": "CUST99999"
  }
}
```

**Response:**
```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST99999' not found"
}
```

---

### Example 8: Error - Email Already Exists

**Request:**
```json
{
  "tool": "create_customer",
  "parameters": {
    "customer_name": "Jane Smith",
    "email": "alice@example.com"
  }
}
```

**Response:**
```json
{
  "error": "ValidationError",
  "message": "Email 'alice@example.com' already exists"
}
```

---

## Additional Information

### Customer ID Generation

Customer IDs are automatically generated in sequential format:

1. Query database for highest existing customer_id
2. If no customers exist, return "CUST00001"
3. Extract numeric portion (e.g., "CUST00042" → "00042")
4. Convert to integer and increment (42 → 43)
5. Format with zero-padding to 5 digits minimum (43 → "00043")
6. Prepend "CUST" prefix ("CUST00043")

**Edge Cases:**
- First customer: CUST00001
- After CUST99999: CUST100000 (6 digits)
- Database rollback: ID uniqueness enforced by primary key constraint

### Search Algorithm

The search functionality uses SQL LIKE queries with case-insensitive matching:

```sql
SELECT * FROM customers 
WHERE 
  LOWER(customer_name) LIKE '%query%' OR
  LOWER(email) LIKE '%query%' OR
  phone_number LIKE '%query%'
ORDER BY customer_name ASC
```

### Timestamp Handling

- **created_at**: Set automatically on record creation
- **updated_at**: Updated automatically on any record modification
- **Format**: ISO 8601 standard
- **Timezone**: UTC recommended for consistency

---

## API Changelog

### Version 0.1.0 (January 15, 2026)

**Initial Release:**
- 8 customer management tools
- 6 MCP resources
- Auto-generated customer IDs
- Multi-field search
- Comprehensive validation
- SSE protocol support

---

**Documentation Version:** 1.0  
**API Version:** 0.1.0  
**Maintained By:** Ramkumar & Training Team  
**Last Updated:** January 15, 2026

For issues or questions, please refer to the project README.md or contact the training team.
