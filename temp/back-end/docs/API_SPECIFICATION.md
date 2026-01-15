# API Specification

## Base URL

```
http://localhost:8000
```

## API Versioning

All API endpoints are versioned using URL path prefixing:

```
/api/v1/{endpoint}
```

## Content Type

All requests and responses use JSON:

```
Content-Type: application/json
```

## Authentication

**Current Version:** No authentication required

**Future Versions:** API key or JWT token authentication may be added

## Rate Limiting

**Default:** Disabled

**When Enabled:**
- 10 requests per 60 seconds (configurable via .env)
- Returns HTTP 429 when limit exceeded

**Response Headers:**
- `X-RateLimit-Limit`: Maximum requests allowed
- `X-RateLimit-Remaining`: Requests remaining in current window
- `X-RateLimit-Reset`: Timestamp when the limit resets

---

## Endpoints

### 1. Chat Endpoint

Send a message to the travel agent assistant and receive a response.

**Endpoint:** `POST /api/v1/chat`

**Request Body:**

```json
{
  "message": "string"
}
```

**Request Parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| message | string | Yes | User's message to the assistant |

**Request Example:**

```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hello, I want to visit Paris next month"
  }'
```

**Success Response:**

**Status Code:** `200 OK`

```json
{
  "response": "Hello! I'm Tripy, your travel agent expert. I'd be delighted to help you plan your trip to Paris next month! Paris is wonderful in February - it's less crowded than summer months...",
  "timestamp": "2026-01-14T10:30:45.123Z",
  "tokens_used": 156
}
```

**Response Fields:**

| Field | Type | Description |
|-------|------|-------------|
| response | string | Assistant's reply message |
| timestamp | string | ISO 8601 timestamp of response |
| tokens_used | integer | Number of tokens consumed by the request |

**Error Responses:**

**400 Bad Request** - Invalid request format

```json
{
  "error": "Validation Error",
  "detail": "Field 'message' is required",
  "timestamp": "2026-01-14T10:30:45.123Z"
}
```

**422 Unprocessable Entity** - Validation error

```json
{
  "detail": [
    {
      "loc": ["body", "message"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

**429 Too Many Requests** - Rate limit exceeded

```json
{
  "error": "Rate limit exceeded",
  "detail": "Too many requests. Please try again later.",
  "timestamp": "2026-01-14T10:30:45.123Z"
}
```

**500 Internal Server Error** - Server error

```json
{
  "error": "Internal Server Error",
  "detail": "An unexpected error occurred",
  "timestamp": "2026-01-14T10:30:45.123Z"
}
```

**503 Service Unavailable** - Azure OpenAI service unavailable

```json
{
  "error": "Service Unavailable",
  "detail": "AI service is temporarily unavailable. Please try again.",
  "timestamp": "2026-01-14T10:30:45.123Z"
}
```

---

### 2. Health Check Endpoint

Check the health status of the API service.

**Endpoint:** `GET /api/v1/health`

**Request:** No parameters required

**Request Example:**

```bash
curl -X GET "http://localhost:8000/api/v1/health"
```

**Success Response:**

**Status Code:** `200 OK`

```json
{
  "status": "healthy",
  "version": "1.0.0",
  "timestamp": "2026-01-14T10:30:45.123Z",
  "uptime_seconds": 3600,
  "environment": "development"
}
```

**Response Fields:**

| Field | Type | Description |
|-------|------|-------------|
| status | string | Service health status: "healthy" or "unhealthy" |
| version | string | API version number |
| timestamp | string | ISO 8601 timestamp of health check |
| uptime_seconds | integer | Seconds since service started |
| environment | string | Current environment (development/production) |

**Error Response:**

**503 Service Unavailable** - Service is unhealthy

```json
{
  "status": "unhealthy",
  "version": "1.0.0",
  "timestamp": "2026-01-14T10:30:45.123Z",
  "error": "Azure OpenAI service connection failed"
}
```

---

### 3. API Documentation Endpoint

Access interactive API documentation (Swagger UI).

**Endpoint:** `GET /api-docs`

**Description:** Opens Swagger UI for interactive API testing

**Request Example:**

```
http://localhost:8000/api-docs
```

**Response:** HTML page with Swagger UI interface

---

### 4. OpenAPI Specification Endpoint

Get the OpenAPI specification in JSON format.

**Endpoint:** `GET /api-docs.json`

**Description:** Returns the complete OpenAPI 3.0 specification

**Request Example:**

```bash
curl -X GET "http://localhost:8000/api-docs.json"
```

**Success Response:**

**Status Code:** `200 OK`

**Content-Type:** `application/json`

Returns the full OpenAPI specification document.

---

## Common Response Patterns

### Success Response Structure

All successful responses follow this pattern:

```json
{
  "response": "...",          // Main response data
  "timestamp": "...",         // ISO 8601 timestamp
  "tokens_used": 0            // Token usage (where applicable)
}
```

### Error Response Structure

All error responses follow this pattern:

```json
{
  "error": "Error Type",
  "detail": "Detailed error message",
  "timestamp": "ISO 8601 timestamp"
}
```

---

## HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| 200 | OK - Request successful |
| 400 | Bad Request - Invalid input |
| 422 | Unprocessable Entity - Validation error |
| 429 | Too Many Requests - Rate limit exceeded |
| 500 | Internal Server Error - Unexpected error |
| 503 | Service Unavailable - External service error |

---

## Data Models

### ChatRequest

```typescript
{
  message: string  // User's message (required, min length: 1)
}
```

### ChatResponse

```typescript
{
  response: string      // Assistant's response
  timestamp: string     // ISO 8601 format
  tokens_used: number   // Integer, >= 0
}
```

### HealthResponse

```typescript
{
  status: "healthy" | "unhealthy"
  version: string
  timestamp: string
  uptime_seconds: number
  environment: string
  error?: string  // Optional, present when unhealthy
}
```

### ErrorResponse

```typescript
{
  error: string
  detail: string
  timestamp: string
}
```

---

## Example Workflows

### Basic Chat Conversation

```bash
# 1. Check if service is healthy
curl http://localhost:8000/api/v1/health

# 2. Send first message
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello"}'

# 3. Continue conversation
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the weather in Paris?"}'

# 4. Ask for travel advice
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Recommend activities for 3 days in Paris"}'
```

### Integration Example (Python)

```python
import requests
import json

BASE_URL = "http://localhost:8000/api/v1"

def chat(message: str) -> dict:
    """Send a chat message to the API"""
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": message},
        headers={"Content-Type": "application/json"}
    )
    response.raise_for_status()
    return response.json()

def check_health() -> dict:
    """Check API health"""
    response = requests.get(f"{BASE_URL}/health")
    return response.json()

# Example usage
if __name__ == "__main__":
    # Check health
    health = check_health()
    print(f"API Status: {health['status']}")
    
    # Chat with assistant
    result = chat("I want to visit Tokyo in spring")
    print(f"Response: {result['response']}")
    print(f"Tokens used: {result['tokens_used']}")
```

### Integration Example (JavaScript)

```javascript
const BASE_URL = "http://localhost:8000/api/v1";

async function chat(message) {
  const response = await fetch(`${BASE_URL}/chat`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message }),
  });
  
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }
  
  return await response.json();
}

async function checkHealth() {
  const response = await fetch(`${BASE_URL}/health`);
  return await response.json();
}

// Example usage
(async () => {
  try {
    // Check health
    const health = await checkHealth();
    console.log(`API Status: ${health.status}`);
    
    // Chat with assistant
    const result = await chat("Plan a trip to London");
    console.log(`Response: ${result.response}`);
    console.log(`Tokens: ${result.tokens_used}`);
  } catch (error) {
    console.error('Error:', error);
  }
})();
```

---

## Assistant Behavior

### Tripy Personality

The assistant follows these guidelines:

1. **Introduction:** Introduces itself as "Tripy" after the first user message
2. **Politeness:** Maintains a friendly and professional tone
3. **Scope:** Only responds to travel-related queries
4. **Boundaries:** For non-travel questions, politely declines and states it doesn't know

### Example Interactions

**Travel Query:**
```
User: "What should I pack for Iceland in winter?"
Tripy: "Hello! I'm Tripy, your travel agent expert. For Iceland in winter, 
        you'll need warm layers, waterproof outerwear, thermal base layers..."
```

**Non-Travel Query:**
```
User: "What's the capital of France?"
Tripy: "I'm sorry, but I'm specifically designed to provide travel advice 
        and trip planning assistance. I don't have information on that topic."
```

### Function Calling

The assistant automatically uses plugins when needed:

- **DateTimePlugin:** For time-related queries
- **LocationPlugin:** For location information
- **WeatherPlugin:** For weather forecasts

This happens transparently without user intervention.

---

## CORS Configuration

**Allowed Origins:** `*` (all origins - development setting)

**Allowed Methods:** GET, POST, PUT, DELETE, OPTIONS

**Allowed Headers:** `*` (all headers)

**Credentials:** Not allowed

---

## Limitations

### Current Limitations

1. **Stateless:** No conversation history persistence between sessions
2. **Single-User:** No multi-user support or session management
3. **No Authentication:** Open access (suitable for development only)
4. **Rate Limiting:** Basic implementation, disabled by default
5. **No Streaming:** Responses are sent after complete generation

### Best Practices

- Keep messages concise for better performance
- Expect 2-5 second response times for complex queries
- Handle network timeouts gracefully (30-second default)
- Implement exponential backoff for retries on errors

---

For additional information, see:
- [Architecture Documentation](ARCHITECTURE.md)
- [Project Structure](PROJECT_STRUCTURE.md)
