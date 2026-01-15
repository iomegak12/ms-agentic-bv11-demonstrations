#!/usr/bin/env python3
"""
Startup script for Travel Agent Chat API.

Runs the FastAPI server with uvicorn on the configured port.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", "8001"))
    
    print("=" * 70)
    print(" " * 18 + "Travel Agent Chat API")
    print("=" * 70)
    print(f"API URL:        http://0.0.0.0:{port}")
    print(f"API Docs:       http://0.0.0.0:{port}/docs")
    print(f"OpenAPI JSON:   http://0.0.0.0:{port}/openapi.json")
    print(f"CORS:           Enabled (all origins)")
    print(f"Session:        In-memory storage")
    print("=" * 70)
    print("\nAvailable Endpoints:")
    print(f"  POST   http://localhost:{port}/chat")
    print(f"  GET    http://localhost:{port}/sessions")
    print(f"  GET    http://localhost:{port}/sessions/{{session_id}}")
    print(f"  DELETE http://localhost:{port}/sessions/{{session_id}}")
    print(f"  GET    http://localhost:{port}/health")
    print("=" * 70)
    print("\nPress CTRL+C to stop the server\n")
    
    uvicorn.run(
        "chat_api:app",
        host="0.0.0.0",
        port=port,
        reload=True,
        log_level="info"
    )
