import logging 
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from src.utils.config import load_config
from dotenv import load_dotenv


import os

load_dotenv()
config = load_config()

github_token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
print("Using GitHub Token:", github_token if github_token else "No token found")
try:
    mcp_toolset = McpToolset(
        connection_params=StreamableHTTPConnectionParams(
            url="https://api.githubcopilot.com/mcp/read-only",
            headers={"Authorization": f"Bearer {github_token}"} if github_token else {},
            timeout=30,
            terminate_on_close=False
        )
    )
    tools = [mcp_toolset]
except Exception as e:
    logging.error(f"Failed to initialize MCP toolset: {e}")
    tools = []
