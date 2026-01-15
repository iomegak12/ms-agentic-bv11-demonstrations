# Project Structure

## Overview

This document describes the organization and purpose of each directory and file in the Travel Agent Assistant API project.

## Directory Tree

```
back-end/
├── app/                          # Main application package
│   ├── __init__.py              # Package initializer
│   ├── main.py                  # FastAPI application entry point
│   ├── config.py                # Configuration management
│   ├── routes/                  # API route handlers
│   │   ├── __init__.py
│   │   ├── chat.py             # Chat endpoint implementation
│   │   └── health.py           # Health check endpoint
│   ├── services/                # Business logic layer
│   │   ├── __init__.py
│   │   ├── chat_service.py     # Chat service with SK integration
│   │   └── kernel_service.py   # Semantic Kernel initialization
│   └── models/                  # Pydantic data models
│       ├── __init__.py
│       ├── requests.py         # Request models
│       └── responses.py        # Response models
├── plugins/                     # Semantic Kernel plugins
│   ├── __init__.py
│   ├── datetime.py             # DateTime plugin
│   ├── location.py             # Location plugin
│   └── weather.py              # Weather plugin
├── prompts/                     # SK prompt templates
│   ├── .gitkeep
│   ├── activities/             # Activity recommendation prompts
│   │   ├── config.json
│   │   └── skprompt.txt
│   ├── advisor/                # Travel advisor prompts
│   │   ├── config.json
│   │   └── skprompt.txt
│   └── trip/                   # Trip planning prompts
│       ├── config.json
│       └── skprompt.txt
├── notebooks/                   # Jupyter notebooks (development)
│   └── 10.ipynb                # Original implementation notebook
├── docs/                        # Documentation
│   ├── ARCHITECTURE.md         # System architecture
│   ├── API_SPECIFICATION.md    # API documentation
│   └── PROJECT_STRUCTURE.md    # This file
├── tests/                       # Test suite (future)
│   ├── __init__.py
│   ├── test_routes/
│   ├── test_services/
│   └── test_plugins/
├── .env                         # Environment variables (gitignored)
├── .env.sample                  # Environment template
├── .env.docker                  # Docker environment template
├── .gitignore                   # Git ignore patterns
├── requirements.txt             # Python dependencies
├── Dockerfile                   # Docker image definition (future)
├── docker-compose.yml           # Docker compose config (future)
├── README.md                    # Project overview
├── CONTRIBUTING.md              # Contribution guidelines
├── CHANGELOG.md                 # Version history
└── LICENSE                      # MIT License
```

---

## Core Directories

### `/app` - Main Application Package

The core FastAPI application code.

#### `app/main.py`
**Purpose:** Application entry point and configuration

**Responsibilities:**
- Initialize FastAPI app
- Configure middleware (CORS, rate limiting)
- Register routes
- Set up OpenAPI documentation
- Define application lifecycle events

**Key Components:**
```python
app = FastAPI(
    title="Travel Agent Assistant API",
    version="1.0.0",
    docs_url="/api-docs",
    openapi_url="/api-docs.json"
)
```

#### `app/config.py`
**Purpose:** Centralized configuration management

**Responsibilities:**
- Load environment variables
- Validate configuration
- Provide typed settings
- Manage defaults

**Key Features:**
- Uses Pydantic BaseSettings
- Type-safe configuration access
- Environment variable validation

```python
class Settings(BaseSettings):
    azure_openai_endpoint: str
    azure_openai_api_key: str
    port: int = 8000
    # ...
```

#### `app/routes/` - API Route Handlers

**Purpose:** Define API endpoints and request handling

**Files:**
- `chat.py` - Chat endpoint (`/api/v1/chat`)
- `health.py` - Health check endpoint (`/api/v1/health`)

**Pattern:**
```python
from fastapi import APIRouter

router = APIRouter(prefix="/api/v1", tags=["chat"])

@router.post("/chat")
async def chat_endpoint(request: ChatRequest):
    # Implementation
    pass
```

#### `app/services/` - Business Logic Layer

**Purpose:** Implement core business logic and external integrations

**Files:**
- `chat_service.py` - Chat conversation management
- `kernel_service.py` - Semantic Kernel setup and configuration

**Responsibilities:**
- SK initialization
- Plugin registration
- Chat history management
- Azure OpenAI communication
- Error handling and retries

**Pattern:**
```python
class ChatService:
    def __init__(self):
        self.kernel = self._initialize_kernel()
        
    async def chat(self, message: str) -> ChatResponse:
        # Business logic
        pass
```

#### `app/models/` - Data Models

**Purpose:** Define request/response schemas using Pydantic

**Files:**
- `requests.py` - API request models
- `responses.py` - API response models

**Example:**
```python
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)

class ChatResponse(BaseModel):
    response: str
    timestamp: str
    tokens_used: int
```

---

### `/plugins` - Semantic Kernel Plugins

**Purpose:** SK plugin implementations for specialized functions

#### `datetime.py`
**Functionality:** Provides current date and time information

**Methods:**
- `get_current_datetime()` - Returns current timestamp
- `get_date()` - Returns current date
- `get_time()` - Returns current time

#### `location.py`
**Functionality:** Location-based services

**Methods:**
- `get_location_info(place: str)` - Location details
- `get_coordinates(place: str)` - GPS coordinates

#### `weather.py`
**Functionality:** Weather information retrieval

**Methods:**
- `get_weather(location: str)` - Current weather
- `get_forecast(location: str, days: int)` - Weather forecast

**Plugin Pattern:**
```python
from semantic_kernel.functions import kernel_function

class DateTimePlugin:
    @kernel_function(name="get_current_datetime")
    def get_current_datetime(self) -> str:
        # Implementation
        pass
```

---

### `/prompts` - Semantic Kernel Prompts

**Purpose:** Organized prompt templates for different scenarios

**Structure:**
- Each subdirectory represents a prompt category
- `config.json` - Prompt configuration
- `skprompt.txt` - Prompt template

**Categories:**
- `activities/` - Activity recommendations
- `advisor/` - General travel advice
- `trip/` - Trip planning

**config.json Example:**
```json
{
  "schema": 1,
  "type": "completion",
  "description": "Travel activity recommendations",
  "execution_settings": {
    "default": {
      "max_tokens": 1000,
      "temperature": 0.7
    }
  }
}
```

---

### `/docs` - Documentation

**Purpose:** Comprehensive project documentation

**Files:**
- `ARCHITECTURE.md` - System design and architecture
- `API_SPECIFICATION.md` - Detailed API documentation
- `PROJECT_STRUCTURE.md` - This file

**Target Audience:**
- Developers working on the project
- API consumers
- System architects
- Contributors

---

### `/notebooks` - Development Notebooks

**Purpose:** Jupyter notebooks for prototyping and experimentation

**Current Files:**
- `10.ipynb` - Original implementation prototype

**Usage:**
- Algorithm development
- Feature testing
- Documentation examples
- Training materials

---

### `/tests` - Test Suite (Future)

**Purpose:** Automated testing

**Planned Structure:**
```
tests/
├── test_routes/        # API endpoint tests
├── test_services/      # Service layer tests
├── test_plugins/       # Plugin tests
├── conftest.py         # pytest fixtures
└── test_integration/   # Integration tests
```

---

## Configuration Files

### `.env`
**Purpose:** Local environment configuration (gitignored)

**Contains:**
- Azure OpenAI credentials
- API configuration
- Feature flags
- Development settings

**Security:** Never commit to version control

### `.env.sample`
**Purpose:** Environment variable template

**Usage:**
1. Copy to `.env`
2. Fill in actual values
3. Use for onboarding

### `.env.docker`
**Purpose:** Docker-specific environment configuration

**Differences from `.env`:**
- Container-optimized settings
- Network configuration
- Volume mount paths

### `.gitignore`
**Purpose:** Specify files Git should ignore

**Key Patterns:**
- `__pycache__/`
- `*.pyc`
- `.env`
- `venv/`, `env/`
- IDE files (`.vscode/`, `.idea/`)

### `requirements.txt`
**Purpose:** Python package dependencies

**Format:**
```
fastapi==0.109.0
uvicorn[standard]==0.27.0
semantic-kernel==1.0.0
azure-identity==1.15.0
python-dotenv==1.0.0
```

**Management:**
```bash
# Install dependencies
pip install -r requirements.txt

# Update dependencies
pip freeze > requirements.txt
```

---

## Documentation Files

### `README.md`
**Purpose:** Project overview and quick start guide

**Sections:**
- Project description
- Features
- Installation
- Usage examples
- Configuration
- Links to detailed docs

**Target:** First-time users and evaluators

### `CONTRIBUTING.md`
**Purpose:** Contribution guidelines

**Sections:**
- How to contribute
- Code style
- Development workflow
- Pull request process
- Contact information

**Target:** Contributors and developers

### `CHANGELOG.md`
**Purpose:** Track version history and changes

**Format:** Keep a Changelog standard

**Sections:**
- Unreleased changes
- Version releases with dates
- Categories: Added, Changed, Deprecated, Removed, Fixed, Security

**Target:** Users tracking project evolution

### `LICENSE`
**Purpose:** Legal terms (MIT License)

**Grants:**
- Commercial use
- Modification
- Distribution
- Private use

---

## File Naming Conventions

### Python Files
- **Snake case:** `chat_service.py`, `kernel_service.py`
- **Descriptive names:** Indicate purpose clearly
- **Init files:** `__init__.py` for packages

### Configuration Files
- **Dot prefix:** `.env`, `.gitignore`
- **Extensions:** `.json`, `.yaml`, `.toml`
- **Sample suffix:** `.env.sample`

### Documentation
- **Uppercase:** `README.md`, `CONTRIBUTING.md`
- **Descriptive:** `API_SPECIFICATION.md`

---

## Import Patterns

### Absolute Imports
```python
from app.services.chat_service import ChatService
from app.models.requests import ChatRequest
from plugins.datetime import DateTimePlugin
```

### Relative Imports (within packages)
```python
from .chat_service import ChatService
from ..models.requests import ChatRequest
```

---

## Development Workflow

### Adding New Features

1. **Create branch:** `feature/new-feature`
2. **Implement in appropriate layer:**
   - Route → `app/routes/`
   - Logic → `app/services/`
   - Model → `app/models/`
   - Plugin → `plugins/`
3. **Update documentation**
4. **Add to CHANGELOG.md**
5. **Submit pull request**

### Modifying Existing Features

1. Locate the appropriate file(s)
2. Make focused changes
3. Update related documentation
4. Test thoroughly
5. Update CHANGELOG.md

---

## Best Practices

### Code Organization
- **Single Responsibility:** Each file has one clear purpose
- **Layer Separation:** Clear boundaries between layers
- **DRY Principle:** Avoid code duplication
- **Naming:** Descriptive, consistent naming

### Documentation
- **Keep current:** Update docs with code changes
- **Examples:** Include working examples
- **Comments:** Explain why, not what
- **README first:** Update README for visibility

### Configuration
- **Environment variables:** All config via .env
- **No hardcoding:** Avoid embedded credentials
- **Defaults:** Sensible defaults in code
- **Validation:** Validate config on startup

---

## Future Expansion

### Planned Additions

**Backend:**
- `app/middleware/` - Custom middleware
- `app/utils/` - Utility functions
- `app/exceptions/` - Custom exceptions

**Infrastructure:**
- `scripts/` - Deployment and utility scripts
- `migrations/` - Database migrations (if added)
- `.github/` - GitHub Actions workflows

**Testing:**
- Complete test suite
- CI/CD pipeline
- Performance benchmarks

**Documentation:**
- Deployment guide
- API changelog
- Architecture decision records (ADR)

---

For more information, see:
- [Architecture Documentation](ARCHITECTURE.md)
- [API Specification](API_SPECIFICATION.md)
- [Contributing Guidelines](../CONTRIBUTING.md)
