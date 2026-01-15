#!/usr/bin/env python3
"""
Uvicorn server startup script for Customer Management MCP Server.

This script starts the FastMCP server with Uvicorn, providing:
- Streamable HTTP with SSE support
- Auto-reload for development
- Configurable host and port
- Production-ready deployment options
"""

import uvicorn
import os
import sys

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mcp_server.server import mcp


def main():
    """Start the FastMCP server with Uvicorn."""
    
    print("=" * 70)
    print(" " * 15 + "Customer Management MCP Server")
    print("=" * 70)
    print(f"Server URL:      http://0.0.0.0:8000")
    print(f"SSE Endpoint:    http://0.0.0.0:8000/sse")
    print(f"Environment:     Development")
    print("=" * 70)
    print("\nMCP Tools Available:")
    print("  - create_customer")
    print("  - get_customer")
    print("  - update_customer")
    print("  - delete_customer")
    print("  - activate_customer")
    print("  - deactivate_customer")
    print("  - search_customers")
    print("  - list_all_customers")
    print("\nMCP Resources Available:")
    print("  - prompt://create-customer-guide")
    print("  - prompt://search-best-practices")
    print("  - prompt://customer-lifecycle")
    print("  - prompt://data-validation")
    print("  - data://sample-customers")
    print("  - docs://api-documentation")
    print("=" * 70)
    print("\nPress CTRL+C to stop the server\n")
    
    # Run FastMCP server using built-in run method
    mcp.run(transport="sse", host="0.0.0.0", port=8000)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n" + "=" * 70)
        print(" " * 20 + "Server stopped by user")
        print("=" * 70)
        sys.exit(0)
