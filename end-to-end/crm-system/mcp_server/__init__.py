"""
MCP Server package for Customer Management System.
"""

from mcp_server.server import mcp
from mcp_server.resources import get_all_prompts, get_sample_data, get_api_documentation

__all__ = ["mcp", "get_all_prompts", "get_sample_data", "get_api_documentation"]
