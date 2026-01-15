# Contributing to Customer Management System

Thank you for your interest in contributing to the Customer Management System! This document provides guidelines and instructions for contributing to the project.

## Main Contributors

- **Ramkumar** - Project Lead & Architecture
- **Training Team** - Development, Testing & Support

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How to Contribute](#how-to-contribute)
3. [Development Setup](#development-setup)
4. [Code Style Guidelines](#code-style-guidelines)
5. [Commit Message Guidelines](#commit-message-guidelines)
6. [Pull Request Process](#pull-request-process)
7. [Testing Guidelines](#testing-guidelines)
8. [Documentation](#documentation)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring environment for all contributors. We expect:

- Respectful and professional communication
- Constructive feedback
- Focus on what is best for the project
- Empathy towards other community members

## How to Contribute

### Reporting Bugs

When reporting bugs, please include:

1. **Description**: Clear description of the issue
2. **Steps to Reproduce**: Detailed steps to reproduce the problem
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Environment**: Python version, OS, dependencies versions
6. **Error Messages**: Any error messages or stack traces

### Suggesting Enhancements

Enhancement suggestions are welcome! Please include:

1. **Use Case**: Describe the problem you're trying to solve
2. **Proposed Solution**: Your suggested approach
3. **Alternatives**: Other solutions you've considered
4. **Additional Context**: Screenshots, examples, or references

### Contributing Code

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly
5. Commit your changes
6. Push to your fork
7. Submit a pull request

## Development Setup

### Prerequisites

- Python 3.12 or higher
- pip package manager
- Git

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd crm-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database**
   ```bash
   python start_server.py
   # Stop with CTRL+C after initialization
   ```

## Code Style Guidelines

### Python Style

We follow **PEP 8** - Python Enhancement Proposal 8 style guide.

#### Key Points:

1. **Indentation**: 4 spaces (no tabs)
2. **Line Length**: Maximum 88 characters (Black formatter standard)
3. **Imports**: Organized in three groups (standard library, third-party, local)
4. **Naming Conventions**:
   - Functions/variables: `snake_case`
   - Classes: `PascalCase`
   - Constants: `UPPER_SNAKE_CASE`
   - Private methods: `_leading_underscore`

#### Example:

```python
"""Module docstring."""

import os
import sys

from sqlalchemy import Column, String
from pydantic import BaseModel

from models import Customer

# Constants
MAX_CUSTOMER_NAME_LENGTH = 255

class CustomerManager:
    """Customer management class."""
    
    def __init__(self):
        """Initialize customer manager."""
        self._session = None
    
    def create_customer(self, customer_name: str, email: str = None) -> Customer:
        """
        Create a new customer.
        
        Args:
            customer_name: Full name of customer
            email: Email address (optional)
        
        Returns:
            Customer: Created customer object
        """
        # Implementation
        pass
```

### Type Hints

Use type hints for all function parameters and return values:

```python
from typing import Optional, List

def search_customers(query: str) -> List[Customer]:
    """Search customers by query."""
    pass

def get_customer(customer_id: str) -> Optional[Customer]:
    """Get customer by ID."""
    pass
```

### Docstrings

Use Google-style docstrings:

```python
def update_customer(customer_id: str, **kwargs) -> Customer:
    """
    Update customer information.
    
    Args:
        customer_id: Unique customer identifier
        **kwargs: Fields to update
    
    Returns:
        Customer: Updated customer object
    
    Raises:
        CustomerNotFoundError: If customer doesn't exist
        ValidationError: If validation fails
    """
    pass
```

## Commit Message Guidelines

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- **feat**: New feature
- **fix**: Bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, missing semicolons, etc.)
- **refactor**: Code refactoring
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

### Examples

```
feat(customer): Add avatar URL support

- Added avatar_url field to Customer model
- Implemented URL validation
- Updated API documentation

Closes #123
```

```
fix(search): Fix case-sensitive email search

Search was not properly handling case-insensitive email queries.
Changed to use ilike() for email searches.

Fixes #456
```

## Pull Request Process

### Before Submitting

1. **Update Documentation**: Ensure README.md and docstrings are updated
2. **Test Thoroughly**: Test all changes manually
3. **Check Code Style**: Ensure code follows style guidelines
4. **Update CHANGELOG**: Add entry to CHANGELOG.md
5. **Rebase on Main**: Ensure your branch is up-to-date

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe testing performed

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] No breaking changes (or documented)
```

### Review Process

1. **Automated Checks**: All CI checks must pass
2. **Code Review**: At least one approval from maintainers
3. **Testing**: Manual testing by reviewer
4. **Merge**: Squash and merge to main branch

## Testing Guidelines

### Manual Testing

Test all CRUD operations:

1. **Create Customer**
   - Test with all fields
   - Test with minimal fields
   - Test validation errors

2. **Get Customer**
   - Test existing customer
   - Test non-existent customer

3. **Update Customer**
   - Test field updates
   - Test email uniqueness
   - Test validation

4. **Delete Customer**
   - Test deletion
   - Test deleting non-existent customer

5. **Search**
   - Test name search
   - Test email search
   - Test phone search
   - Test case-insensitivity

6. **Activation/Deactivation**
   - Test status changes
   - Verify timestamp updates

### Test Coverage

While automated tests are not required for this version, ensure:

- All features work as documented
- Error handling works correctly
- Edge cases are handled
- Performance is acceptable

## Documentation

### Code Documentation

- All functions must have docstrings
- Complex logic should have inline comments
- Module-level docstrings for all modules

### API Documentation

Update `docs/API_DOCUMENTATION.md` for:

- New endpoints/tools
- Changed parameters
- New error codes
- Usage examples

### README Updates

Update README.md for:

- New features
- Changed installation steps
- New dependencies
- Usage examples

## Questions?

If you have questions about contributing:

1. Check existing documentation
2. Review closed issues and PRs
3. Contact the Training Team
4. Create a discussion issue

## Recognition

All contributors will be recognized in:

- CHANGELOG.md (per release)
- Project documentation
- Release notes

Thank you for contributing to the Customer Management System! 🎉

---

**Maintained by Ramkumar & Training Team**  
**Version:** 0.1.0  
**Last Updated:** January 15, 2026
