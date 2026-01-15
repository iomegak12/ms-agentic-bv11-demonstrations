# Architecture Overview

## System Design

The Travel Agent Assistant API is built using a modern, async-first architecture leveraging FastAPI and Azure OpenAI through Semantic Kernel. The system is designed to be stateless, scalable, and maintainable.

## High-Level Architecture

```
┌─────────────────┐
│   API Client    │
│  (HTTP/REST)    │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────────┐
│         FastAPI Application             │
│  ┌───────────────────────────────────┐  │
│  │     API Routes Layer (v1)         │  │
│  │  - /api/v1/chat                   │  │
│  │  - /api/v1/health                 │  │
│  │  - /api-docs                      │  │
│  └───────────┬───────────────────────┘  │
│              │                           │
│  ┌───────────▼───────────────────────┐  │
│  │    Services Layer                 │  │
│  │  - ChatService                    │  │
│  │  - Kernel Management              │  │
│  └───────────┬───────────────────────┘  │
│              │                           │
│  ┌───────────▼───────────────────────┐  │
│  │   Semantic Kernel Integration     │  │
│  │  - Azure Chat Completion          │  │
│  │  - Function Choice Behavior       │  │
│  │  - Chat History Management        │  │
│  └───────────┬───────────────────────┘  │
└──────────────┼───────────────────────────┘
               │
       ┌───────┴───────┐
       │               │
       ▼               ▼
┌─────────────┐  ┌─────────────┐
│   Plugins   │  │ Azure OpenAI│
│  - DateTime │  │   Service   │
│  - Location │  └─────────────┘
│  - Weather  │
└─────────────┘
```

## Component Architecture

### 1. API Layer (`app/routes/`)

**Responsibility:** Handle HTTP requests and responses

- **Route Handlers:** Define API endpoints with versioning
- **Request Validation:** Pydantic models for input validation
- **Response Formatting:** Standardized JSON responses with metadata
- **Error Handling:** Centralized exception handling

**Key Features:**
- API versioning (`/api/v1/`)
- Auto-generated OpenAPI documentation
- CORS middleware support
- Optional rate limiting

### 2. Service Layer (`app/services/`)

**Responsibility:** Business logic and orchestration

- **ChatService:** Manages conversation flow and SK integration
- **Kernel Initialization:** Sets up Semantic Kernel with plugins
- **Plugin Management:** Registers and configures SK plugins
- **Configuration:** Loads and validates environment settings

**Key Features:**
- Async/await patterns for performance
- Stateless conversation handling
- Plugin auto-invocation
- Error recovery and logging

### 3. Models Layer (`app/models/`)

**Responsibility:** Data structures and validation

- **Request Models:** Pydantic models for incoming data
- **Response Models:** Structured API responses
- **Configuration Models:** Environment variable schemas

**Key Features:**
- Strong typing with Pydantic
- Automatic validation
- JSON schema generation for OpenAPI

### 4. Configuration Layer (`app/config.py`)

**Responsibility:** Environment and settings management

- **Environment Variables:** Load from .env files
- **Validation:** Ensure required settings are present
- **Defaults:** Provide sensible default values
- **Type Safety:** Use Pydantic Settings for configuration

### 5. Plugin Layer (`plugins/`)

**Responsibility:** Semantic Kernel plugin implementations

- **DateTimePlugin:** Current date/time information
- **LocationPlugin:** Location-based services
- **WeatherPlugin:** Weather data retrieval

**Key Features:**
- SK-native plugin structure
- Decorated functions for auto-discovery
- Context-aware execution

### 6. Prompt Layer (`prompts/`)

**Responsibility:** SK prompt templates and configurations

- **System Instructions:** Tripy persona and behavior
- **Prompt Engineering:** Structured prompts for different scenarios
- **Configuration:** JSON configs for prompt settings

## Data Flow

### Chat Request Flow

```
1. Client sends POST to /api/v1/chat
   ↓
2. FastAPI route validates request (Pydantic)
   ↓
3. ChatService receives message
   ↓
4. Message added to chat history
   ↓
5. Semantic Kernel processes with system prompt
   ↓
6. SK auto-invokes plugins as needed
   │
   ├─→ DateTimePlugin (if time info needed)
   ├─→ LocationPlugin (if location info needed)
   └─→ WeatherPlugin (if weather info needed)
   ↓
7. Azure OpenAI generates response
   ↓
8. Response added to chat history
   ↓
9. Service formats response with metadata
   ↓
10. FastAPI returns JSON to client
```

### Health Check Flow

```
1. Client sends GET to /api/v1/health
   ↓
2. Route handler checks service status
   ↓
3. Returns health metrics (status, uptime, version)
```

## Key Design Decisions

### Stateless Architecture

**Decision:** No server-side session storage

**Rationale:**
- Simplifies deployment and scaling
- Reduces memory footprint
- Easier to debug and maintain
- Client manages conversation context

**Trade-offs:**
- Full history sent with each request (higher bandwidth)
- No cross-request conversation persistence

### Async-First Design

**Decision:** Use async/await throughout

**Rationale:**
- Better concurrency for I/O-bound operations
- Efficient handling of Azure OpenAI API calls
- Improved throughput under load
- Native FastAPI async support

### Plugin-Based Extensibility

**Decision:** Use Semantic Kernel plugin architecture

**Rationale:**
- Easy to add new capabilities
- Clean separation of concerns
- SK handles function calling automatically
- Testable in isolation

### API Versioning

**Decision:** Version prefix in URL (`/api/v1/`)

**Rationale:**
- Clear upgrade path for breaking changes
- Client can choose version explicitly
- Allows parallel version support

## Technology Stack

### Core Framework
- **FastAPI:** Modern, fast web framework with automatic OpenAPI
- **Uvicorn:** ASGI server for production deployment
- **Pydantic:** Data validation and settings management

### AI/ML Integration
- **Semantic Kernel:** Orchestration framework for AI services
- **Azure OpenAI:** LLM provider for conversational AI
- **OpenAI Python SDK:** Client library for Azure OpenAI

### Development Tools
- **python-dotenv:** Environment variable management
- **asyncio:** Async programming support

## Security Considerations

### Current Implementation
- No authentication (single-user deployment)
- Optional rate limiting
- Input validation via Pydantic
- CORS with wildcard (development setting)

### Future Enhancements
- API key authentication
- JWT token support
- Request signing
- IP whitelisting
- Enhanced CORS policies

## Performance Characteristics

### Expected Performance
- **Latency:** ~2-5 seconds per chat request (Azure OpenAI dependent)
- **Throughput:** Limited by Azure OpenAI quota
- **Memory:** Low footprint due to stateless design
- **Concurrency:** High (async I/O)

### Optimization Strategies
- Async operations throughout
- Connection pooling for Azure API
- Minimal middleware overhead
- Efficient JSON serialization

## Scalability

### Horizontal Scaling
- Stateless design enables easy horizontal scaling
- No shared state between instances
- Load balancer compatible

### Vertical Scaling
- Async design maximizes single-instance throughput
- Memory efficient
- CPU usage primarily from JSON processing

## Monitoring and Observability

### Current Capabilities
- Health check endpoint
- Basic logging
- Error tracking

### Future Enhancements
- Structured logging with correlation IDs
- Metrics collection (Prometheus)
- Distributed tracing
- Performance monitoring

## Extension Points

### Adding New Endpoints
1. Create route handler in `app/routes/`
2. Define request/response models
3. Implement service logic
4. Update API documentation

### Adding New Plugins
1. Create plugin class in `plugins/`
2. Implement SK-decorated functions
3. Register in kernel initialization
4. Update function choice behavior filters

### Modifying AI Behavior
1. Update system message in prompts
2. Adjust execution settings
3. Fine-tune model parameters in .env

## Deployment Architecture

### Development
- Local uvicorn server
- SQLite or in-memory data (future)
- Hot reload enabled

### Production (Future)
- Docker containerization
- Azure App Service / Container Apps
- Redis for rate limiting
- Application Insights for monitoring

## Error Handling Strategy

### Layers of Error Handling

1. **Input Validation:** Pydantic catches malformed requests
2. **Business Logic:** Service layer handles expected errors
3. **External Services:** Retry logic for Azure API failures
4. **Global Handler:** FastAPI exception handlers for unexpected errors

### Error Response Format

```json
{
  "error": "Error description",
  "detail": "Detailed error message",
  "timestamp": "2026-01-14T10:30:00Z"
}
```

## Future Architecture Considerations

### Potential Enhancements
- Database integration for persistence
- WebSocket support for streaming responses
- Multi-user session management
- Background task queue
- Caching layer (Redis)
- Message broker for async processing
- Microservices decomposition

---

This architecture is designed to be simple, maintainable, and extensible while providing a solid foundation for future enhancements.
