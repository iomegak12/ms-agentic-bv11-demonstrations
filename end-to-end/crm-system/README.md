# Customer Management System

FastMCP-based customer relationship management system with SQLite database and Streamable HTTP SSE protocol support.

## Overview

The Customer Management System is a Python-based FastMCP server that provides comprehensive customer relationship management capabilities. Built on Python 3.12 with FastMCP framework, it offers complete CRUD operations, multi-field search, and customer lifecycle management through the Model Context Protocol.

## Features

- **Auto-generated Customer IDs**: Sequential CUST00001 format with zero-padding
- **Complete CRUD Operations**: Create, read, update, delete customer records
- **Multi-field Search**: Search across customer names, emails, and phone numbers
- **Customer Lifecycle Management**: Activate and deactivate customer accounts
- **MCP Resources**: Built-in prompts, documentation, and sample data
- **SSE Protocol Support**: Real-time updates via Server-Sent Events
- **Data Validation**: Comprehensive field validation for all customer data
- **Error Handling**: Custom exceptions with clear error messages
- **SQLite Database**: Lightweight, file-based data persistence

## Prerequisites

- **Python**: 3.12 or higher
- **pip**: Latest version
- **Operating System**: Windows, macOS, or Linux

## Installation

### 1. Clone or Download the Project

```bash
cd crm-system
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Database Setup

The database is automatically initialized on first run. The SQLite database file will be created at:

```
crm-system/db/customers.db
```

**Database Schema:**
- customer_id (Primary Key, Auto-generated)
- customer_name
- email (Unique)
- phone_number
- address
- credit_limit
- active_status
- remarks
- avatar_url
- created_at (Timestamp)
- updated_at (Timestamp)

## Running the Server

### Development Mode (with auto-reload)

```bash
python start_server.py
```

The server will start on `http://0.0.0.0:8000` with auto-reload enabled.

### Production Mode

```bash
uvicorn mcp_server.server:mcp --host 0.0.0.0 --port 8000 --workers 4
```

### Verify Server is Running

```bash
curl http://localhost:8000/sse
```

You should see an SSE event stream connection.

## API Usage

### MCP Tools (Operations)

The system provides 8 customer management tools:

1. **create_customer** - Create new customer record
2. **get_customer** - Retrieve customer by ID
3. **update_customer** - Update customer information
4. **delete_customer** - Permanently delete customer
5. **activate_customer** - Activate customer account
6. **deactivate_customer** - Deactivate customer account
7. **search_customers** - Search customers by name, email, or phone
8. **list_all_customers** - List all customers

### Example: Creating a Customer

```python
{
  "tool": "create_customer",
  "parameters": {
    "customer_name": "John Doe",
    "email": "john.doe@example.com",
    "phone_number": "+1-555-0123",
    "address": "123 Main St, New York, NY 10001",
    "credit_limit": 5000,
    "active_status": true,
    "remarks": "VIP customer"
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

### Example: Searching Customers

```python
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
      "phone_number": "+1-555-0123",
      "active_status": true
    }
  ]
}
```

## MCP Resources

The system provides 6 MCP resources for guidance and reference:

1. **prompt://create-customer-guide** - Guide for creating customer records
2. **prompt://search-best-practices** - Search tips and best practices
3. **prompt://customer-lifecycle** - Customer lifecycle management guide
4. **prompt://data-validation** - Field validation rules
5. **data://sample-customers** - Sample customer data (3 records)
6. **docs://api-documentation** - Complete API documentation

## Project Structure

```
crm-system/
├── db/                              # Database storage
│   └── customers.db                 # SQLite database file
├── docs/                            # Documentation
│   ├── API_DOCUMENTATION.md
│   └── CUSTOMER_SYSTEM_PROJECT_SPECIFICATION_GUIDE.md
├── mcp_server/                      # MCP server implementation
│   ├── __init__.py
│   ├── resources.py                 # MCP resources
│   └── server.py                    # Main MCP server
├── models/                          # Database models
│   ├── __init__.py
│   ├── customer.py                  # Customer model
│   └── database.py                  # Database configuration
├── customer_management.py           # Business logic layer
├── start_server.py                  # Uvicorn startup script
├── requirements.txt                 # Dependencies
├── .gitignore                       # Git ignore rules
├── README.md                        # This file
├── CONTRIBUTING.md                  # Contribution guidelines
├── CHANGELOG.md                     # Version history
└── LICENSE                          # MIT License
```

## Field Validation

### Email
- Format: `user@example.com`
- Must be unique
- Optional field

### Phone Number
- Format: `+1-555-0123` or `(555) 012-3456`
- International format preferred
- Optional field

### Credit Limit
- Type: Integer
- Minimum: 0
- Represents dollars

### Avatar URL
- Format: `https://example.com/avatar.jpg`
- Must be HTTP/HTTPS
- Supported: .jpg, .jpeg, .png, .gif, .webp
- Optional field

## Error Handling

All errors return JSON with error type and message:

```json
{
  "error": "CustomerNotFound",
  "message": "Customer with ID 'CUST99999' not found"
}
```

**Error Types:**
- `CustomerNotFound` - Customer doesn't exist
- `ValidationError` - Invalid input data
- `DatabaseError` - Database operation failed
- `UnexpectedError` - Unexpected error occurred

## Customer ID Format

Customer IDs are auto-generated in sequential format:
- **Pattern**: `CUST` + 5-digit zero-padded number
- **Examples**: CUST00001, CUST00002, CUST00099, CUST10000

After CUST99999, the system continues with 6 digits (CUST100000).

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

**Main Contributors:**
- **Ramkumar** - Project Lead
- **Training Team** - Development & Support

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and changes.

## Support

For issues, questions, or feature requests, please contact the training team.

## Version

**Current Version:** 0.1.0  
**Release Date:** January 15, 2026  
**Python Version:** 3.12  
**Framework:** FastMCP

---

**Built with ❤️ by Ramkumar & Training Team**
