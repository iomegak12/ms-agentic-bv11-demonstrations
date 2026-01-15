# Travel Agent Assistant API

A FastAPI-based REST API that provides an intelligent travel agent assistant powered by Azure OpenAI and Semantic Kernel. The assistant, named "Tripy," helps users with travel-related queries using real-time weather, location, and datetime information.

## Features

- 🤖 AI-powered travel agent with specialized knowledge
- 🌦️ Real-time weather information integration
- 📍 Location-based services
- ⏰ Date and time utilities
- 🚀 Fast and async API built with FastAPI
- 📝 Auto-generated OpenAPI/Swagger documentation
- 🔧 Configurable rate limiting
- 🐳 Docker support

## Quick Start

### Prerequisites

- Python 3.10 or higher
- Azure OpenAI API credentials
- pip or poetry for dependency management

### Installation

1. **Clone the repository**
   ```bash
   cd back-end
   ```

2. **Create virtual environment**
   ```bash
   python -m venv env
   env\Scripts\activate  # Windows
   # source env/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.sample .env
   # Edit .env with your Azure OpenAI credentials
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

6. **Access the API**
   - API Base: http://localhost:8000
   - Swagger UI: http://localhost:8000/api-docs
   - OpenAPI JSON: http://localhost:8000/api-docs.json
   - Health Check: http://localhost:8000/api/v1/health

## Basic Usage

### Chat with Tripy

```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, I need help planning a trip to Paris"}'
```

**Response:**
```json
{
  "response": "Hello! I'm Tripy, your travel agent expert. I'd be happy to help you plan your trip to Paris! ...",
  "timestamp": "2026-01-14T10:30:00Z",
  "tokens_used": 150
}
```

### Check API Health

```bash
curl "http://localhost:8000/api/v1/health"
```

## Project Structure

See [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md) for detailed information.

```
back-end/
├── app/
│   ├── main.py           # FastAPI application entry point
│   ├── routes/           # API route handlers
│   ├── services/         # Business logic and SK integration
│   ├── models/           # Pydantic models
│   └── config.py         # Configuration management
├── plugins/              # Semantic Kernel plugins
├── prompts/              # SK prompt templates
├── docs/                 # Documentation
├── requirements.txt      # Python dependencies
└── .env                  # Environment configuration
```

## Configuration

All configuration is managed through environment variables in `.env` file:

- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI service endpoint
- `AZURE_OPENAI_API_KEY` - API key for authentication
- `AZURE_OPENAI_DEPLOYMENT_NAME` - Model deployment name
- `PORT` - API server port (default: 8000)
- `ENABLE_RATE_LIMIT` - Enable/disable rate limiting (default: false)
- `RATE_LIMIT_REQUESTS` - Requests per window (default: 10)
- `RATE_LIMIT_WINDOW` - Time window in seconds (default: 60)

See [.env.sample](.env.sample) for complete configuration options.

## Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [API Specification](docs/API_SPECIFICATION.md)
- [Project Structure](docs/PROJECT_STRUCTURE.md)
- [Contributing Guidelines](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Development

### Running in Development Mode

```bash
uvicorn app.main:app --reload --port 8000
```

### Docker Support

```bash
# Build image
docker build -t travel-agent-api .

# Run container
docker run -p 8000:8000 --env-file .env.docker travel-agent-api
```

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For issues, questions, or contributions, please contact the development team.

---

**Built with ❤️ by Ramkumar and the Training Team**
