import sys
from pathlib import Path

# Add the project root to sys.path so subagents can import from src
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

# Import the orchestrator agent
from .orchestrator import orchestrator as root_agent


__all__ = ["root_agent"]
