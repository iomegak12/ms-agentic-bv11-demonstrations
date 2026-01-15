"""
Travel Agent Chat API using FastAPI and Semantic Kernel.

This API exposes the travel agent assistant as a REST endpoint with
session management, automatic function calling, and CORS support.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime
import uuid
import os
from dotenv import load_dotenv

from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.open_ai import (
    AzureChatCompletion,
    AzureChatPromptExecutionSettings,
)
from semantic_kernel.contents.chat_history import ChatHistory
from semantic_kernel.connectors.ai import FunctionChoiceBehavior
from plugins.datetime import DateTimePlugin
from plugins.location import LocationPlugin
from plugins.weather import WeatherPlugin

# Load environment variables
load_dotenv(override=True)

# Initialize FastAPI app
app = FastAPI(
    title="Travel Agent Chat API",
    description="AI-powered travel agent assistant with automatic function calling",
    version="1.0.0"
)

# Enable CORS for all domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # All domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory session storage
sessions: Dict[str, ChatHistory] = {}

# Initialize Semantic Kernel
kernel = Kernel()
azure_chat_completion = AzureChatCompletion(service_id="travel_agent_chat")
kernel.add_service(azure_chat_completion)

# Add plugins
kernel.add_plugin(LocationPlugin(), plugin_name="location_plugin")
kernel.add_plugin(DateTimePlugin(), plugin_name="time_plugin")
kernel.add_plugin(WeatherPlugin(), plugin_name="weather_plugin")

# Configure automatic function calling
execution_settings = AzureChatPromptExecutionSettings(
    function_choice_behavior=FunctionChoiceBehavior.Auto(
        auto_invoke=True,
        filters={
            "included_plugins": [
                "time_plugin",
                "location_plugin",
                "weather_plugin",
            ]
        },
    )
)

# System message for travel agent persona
SYSTEM_MESSAGE = """You are travel agent expert, Tripy, be polite and introduce yourself after first user message and 
make sure you are helpful and give only trip advice, 
if there is anything else, do not respond and say you don't know"""


# ============================================================================
# Request/Response Models
# ============================================================================

class ChatRequest(BaseModel):
    """Chat request model."""
    message: str = Field(..., description="User message", min_length=1)
    session_id: Optional[str] = Field(None, description="Session ID (creates new if not provided)")


class FunctionCall(BaseModel):
    """Function call metadata."""
    plugin: str
    function: str
    arguments: Dict[str, Any]


class ChatResponse(BaseModel):
    """Chat response model with metadata."""
    session_id: str = Field(..., description="Session ID for this conversation")
    message: str = Field(..., description="Assistant response")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Response metadata")
    timestamp: str = Field(..., description="Response timestamp")


class SessionInfo(BaseModel):
    """Session information."""
    session_id: str
    message_count: int
    created_at: str


# ============================================================================
# Helper Functions
# ============================================================================

def get_or_create_session(session_id: Optional[str] = None) -> tuple[str, ChatHistory]:
    """
    Get existing session or create new one.
    
    Args:
        session_id: Optional session ID
    
    Returns:
        Tuple of (session_id, chat_history)
    """
    if session_id and session_id in sessions:
        return session_id, sessions[session_id]
    
    # Create new session
    new_session_id = session_id or str(uuid.uuid4())
    history = ChatHistory()
    history.add_system_message(SYSTEM_MESSAGE)
    sessions[new_session_id] = history
    
    return new_session_id, history


def extract_metadata(result) -> Dict[str, Any]:
    """
    Extract metadata from chat result.
    
    Args:
        result: Chat message content result
    
    Returns:
        Dictionary with metadata
    """
    metadata = {
        "model": getattr(result, "model_id", None),
        "finish_reason": getattr(result, "finish_reason", None),
        "role": str(getattr(result, "role", None)),
    }
    
    # Extract function calls if any
    if hasattr(result, "items") and result.items:
        function_calls = []
        for item in result.items:
            if hasattr(item, "function_name") and item.function_name:
                function_calls.append({
                    "plugin": getattr(item, "plugin_name", "unknown"),
                    "function": item.function_name,
                    "arguments": getattr(item, "arguments", {})
                })
        if function_calls:
            metadata["function_calls"] = function_calls
    
    return metadata


# ============================================================================
# API Endpoints
# ============================================================================

@app.get("/", tags=["Info"])
async def root():
    """API root endpoint with information."""
    return {
        "service": "Travel Agent Chat API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "chat": "POST /chat",
            "sessions": "GET /sessions",
            "session_details": "GET /sessions/{session_id}",
            "delete_session": "DELETE /sessions/{session_id}"
        }
    }


@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest):
    """
    Send a message to the travel agent assistant.
    
    - **message**: User message to send
    - **session_id**: Optional session ID (creates new session if not provided)
    
    Returns assistant response with metadata.
    """
    try:
        # Get or create session
        session_id, history = get_or_create_session(request.session_id)
        
        # Add user message to history
        history.add_user_message(request.message)
        
        # Get response from AI with automatic function calling
        result = await azure_chat_completion.get_chat_message_content(
            chat_history=history,
            settings=execution_settings,
            kernel=kernel,
        )
        
        # Add assistant response to history
        history.add_message(result)
        
        # Extract metadata
        metadata = extract_metadata(result)
        metadata["message_count"] = len(history.messages)
        
        return ChatResponse(
            session_id=session_id,
            message=str(result),
            metadata=metadata,
            timestamp=datetime.utcnow().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")


@app.get("/sessions", response_model=List[SessionInfo], tags=["Session Management"])
async def list_sessions():
    """List all active sessions."""
    session_list = []
    for session_id, history in sessions.items():
        session_list.append(SessionInfo(
            session_id=session_id,
            message_count=len(history.messages),
            created_at=datetime.utcnow().isoformat()  # Simplified for in-memory
        ))
    return session_list


@app.get("/sessions/{session_id}", tags=["Session Management"])
async def get_session(session_id: str):
    """Get session details and conversation history."""
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    history = sessions[session_id]
    messages = []
    
    for msg in history.messages:
        messages.append({
            "role": str(msg.role),
            "content": str(msg.content)
        })
    
    return {
        "session_id": session_id,
        "message_count": len(messages),
        "messages": messages
    }


@app.delete("/sessions/{session_id}", tags=["Session Management"])
async def delete_session(session_id: str):
    """Delete a session and its history."""
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    del sessions[session_id]
    
    return {
        "status": "success",
        "message": f"Session {session_id} deleted"
    }


@app.get("/health", tags=["Info"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "active_sessions": len(sessions),
        "kernel_plugins": [
            "location_plugin",
            "time_plugin",
            "weather_plugin"
        ]
    }


# ============================================================================
# Startup/Shutdown Events
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Log startup information."""
    print("=" * 70)
    print(" " * 20 + "Travel Agent Chat API")
    print("=" * 70)
    print(f"Port: {os.getenv('PORT', '8001')}")
    print(f"CORS: Enabled (all origins)")
    print(f"Session Storage: In-memory")
    print(f"Plugins: location_plugin, time_plugin, weather_plugin")
    print("=" * 70)


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    print("\nShutting down Travel Agent Chat API...")
    sessions.clear()


if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", "8001"))
    
    uvicorn.run(
        "chat_api:app",
        host="0.0.0.0",
        port=port,
        reload=True,
        log_level="info"
    )
