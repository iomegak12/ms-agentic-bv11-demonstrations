# Contributing to Travel Agent Assistant API

Thank you for your interest in contributing to the Travel Agent Assistant API! This document provides guidelines and information for contributors.

## Main Contributors

- **Ramkumar** - Project Lead & Core Developer
- **Training Team** - Core Development & Maintenance

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:

1. Check if the issue already exists in the issue tracker
2. Create a new issue with:
   - Clear, descriptive title
   - Detailed description of the problem or suggestion
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Environment details (OS, Python version, etc.)

### Code Contributions

#### Getting Started

1. **Fork and clone the repository**
   ```bash
   git clone <repository-url>
   cd back-end
   ```

2. **Set up development environment**
   ```bash
   python -m venv env
   env\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

3. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

#### Development Guidelines

**Code Style**
- Follow PEP 8 guidelines for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and single-purpose

**Project Standards**
- Maintain existing project structure
- Update documentation for new features
- Add type hints where applicable
- Use async/await patterns consistently

**Before Submitting**
- Test your changes locally
- Ensure code runs without errors
- Update relevant documentation
- Add entry to CHANGELOG.md

#### Commit Messages

Use clear, descriptive commit messages:

```
feat: Add new endpoint for trip recommendations
fix: Resolve rate limiting configuration issue
docs: Update API specification for chat endpoint
refactor: Improve plugin initialization logic
```

Prefix types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `refactor`: Code refactoring
- `chore`: Maintenance tasks

#### Pull Request Process

1. Ensure your code follows project guidelines
2. Update documentation as needed
3. Add a clear description of changes
4. Reference any related issues
5. Wait for review from maintainers

### Documentation Contributions

Documentation improvements are always welcome:

- Fix typos or unclear explanations
- Add examples or use cases
- Improve API documentation
- Translate documentation (if applicable)

## Development Workflow

### Directory Structure

Maintain the existing structure when adding new features:

- Routes → `app/routes/`
- Business logic → `app/services/`
- Data models → `app/models/`
- Plugins → `plugins/`
- Documentation → `docs/`

### Environment Configuration

- Use `.env.sample` as template
- Never commit `.env` files with credentials
- Document new environment variables in `.env.sample`

### Adding New Features

1. **Plan the feature**
   - Discuss major features with maintainers first
   - Document the design approach

2. **Implement**
   - Follow existing patterns
   - Keep changes focused
   - Maintain backward compatibility when possible

3. **Document**
   - Update API_SPECIFICATION.md for new endpoints
   - Update ARCHITECTURE.md for architectural changes
   - Add usage examples in README.md

4. **Update changelog**
   - Add entry in CHANGELOG.md under "Unreleased"

## Questions and Support

For questions or discussions:
- Open an issue for general questions
- Contact the Training Team for architectural decisions
- Reach out to Ramkumar for project direction

## Code of Conduct

- Be respectful and constructive
- Focus on the code, not the person
- Welcome newcomers and help them learn
- Maintain a positive and inclusive environment

## Recognition

Contributors will be acknowledged in:
- CHANGELOG.md for their contributions
- Project documentation where applicable

---

Thank you for contributing to making this project better!

**Maintained by Ramkumar and the Training Team**
