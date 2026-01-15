# Changelog

All notable changes to the Customer Management System will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-01-15

### Added

#### Core Features
- Initial release of Customer Management System
- FastMCP server implementation with SQLite database backend
- Streamable HTTP with Server-Sent Events (SSE) protocol support
- Uvicorn-based deployment for production and development environments

#### Customer Management
- Auto-generated customer IDs in CUST00001 format (sequential, zero-padded)
- Complete CRUD operations for customer records:
  - `create_customer` - Create new customer with validation
  - `get_customer` - Retrieve customer by ID
  - `update_customer` - Update customer information
  - `delete_customer` - Permanently delete customer
  - `activate_customer` - Activate customer account
  - `deactivate_customer` - Deactivate customer account
  - `search_customers` - Multi-field search across name, email, phone
  - `list_all_customers` - List all customers ordered by name

#### Database Schema
- Customer table with 11 fields:
  - `customer_id` (VARCHAR(10), Primary Key, Auto-generated)
  - `customer_name` (VARCHAR(255), NOT NULL, Indexed)
  - `email` (VARCHAR(255), UNIQUE, Indexed)
  - `phone_number` (VARCHAR(20))
  - `address` (TEXT)
  - `credit_limit` (INTEGER, DEFAULT 0)
  - `active_status` (BOOLEAN, DEFAULT TRUE)
  - `remarks` (TEXT)
  - `avatar_url` (VARCHAR(500))
  - `created_at` (TIMESTAMP, Auto-managed)
  - `updated_at` (TIMESTAMP, Auto-managed)
- Email uniqueness constraint
- Indexed fields for optimized searching

#### Data Validation
- Pydantic-based validation models:
  - Email format validation with EmailStr
  - Phone number pattern validation (international format)
  - Avatar URL validation (HTTP/HTTPS with image extensions)
  - Credit limit minimum value validation (non-negative)
  - Field length constraints
- Custom validation error messages

#### Error Handling
- Custom exception hierarchy:
  - `CustomerError` - Base exception
  - `CustomerNotFoundError` - Customer not found
  - `CustomerValidationError` - Validation failures
  - `CustomerDatabaseError` - Database operation failures
- Structured JSON error responses with error type and message

#### MCP Resources
- Six comprehensive MCP resources:
  1. `prompt://create-customer-guide` - Customer creation guide with best practices
  2. `prompt://search-best-practices` - Search tips and strategies
  3. `prompt://customer-lifecycle` - Lifecycle management guide
  4. `prompt://data-validation` - Field validation rules and patterns
  5. `data://sample-customers` - Three sample customer records
  6. `docs://api-documentation` - Complete API documentation

#### Project Infrastructure
- Modular project structure with separate layers:
  - `models/` - Database models and configuration
  - `mcp_server/` - MCP server and resources
  - `customer_management.py` - Business logic layer
  - `start_server.py` - Deployment script
- Database auto-initialization on first run
- SQLite file-based storage in `db/` directory

#### Documentation
- Comprehensive README.md with:
  - Installation instructions
  - Usage examples
  - API reference
  - Field validation rules
- CONTRIBUTING.md with development guidelines
- API_DOCUMENTATION.md with complete endpoint reference
- CUSTOMER_SYSTEM_PROJECT_SPECIFICATION_GUIDE.md for training
- MIT LICENSE file

#### Dependencies
- `fastmcp >= 0.5.0` - FastMCP framework
- `uvicorn >= 0.27.0` - ASGI server with SSE support
- `sqlalchemy >= 2.0.0` - Database ORM
- `pydantic >= 2.5.0` - Data validation
- `python-dotenv >= 1.0.0` - Environment management
- Python 3.12 compatibility

#### Developer Experience
- Auto-reload support for development mode
- Detailed startup information display
- Comprehensive logging
- Clear error messages
- Type hints throughout codebase
- Google-style docstrings

### Technical Details

**Architecture:**
- Three-layer architecture: Models → Business Logic → MCP Server
- SQLAlchemy ORM with declarative base
- Session management with context managers
- Pydantic validation models

**Database:**
- SQLite 3 with connection pooling
- Automatic schema migration on startup
- Transaction management with rollback support
- Optimized queries with filters and indexes

**API Design:**
- RESTful principles through MCP tools
- JSON request/response format
- Consistent error response structure
- Optional parameters with sensible defaults

**Security:**
- Input validation on all fields
- Email uniqueness enforcement
- SQL injection prevention (ORM)
- Type safety with Pydantic

### Known Limitations

- Single-threaded SQLite (suitable for development and small deployments)
- No authentication/authorization in v0.1.0
- No automated tests in initial release
- No database migration tool (planned for future release)

### Contributors

- **Ramkumar** - Project Lead, Architecture, Core Development
- **Training Team** - Development Support, Documentation, Testing

---

## [Unreleased]

### Planned Features

- User authentication and authorization
- Database migration support with Alembic
- Automated test suite (unit and integration tests)
- PostgreSQL/MySQL support for production
- Pagination for list operations
- Advanced filtering and sorting
- Customer import/export functionality
- Audit logging for all operations
- API rate limiting
- WebSocket support for real-time updates

---

**Format:** Based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)  
**Versioning:** [Semantic Versioning](https://semver.org/spec/v2.0.0.html)  
**Maintained by:** Ramkumar & Training Team
