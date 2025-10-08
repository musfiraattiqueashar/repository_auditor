import pytest
import sys
from pathlib import Path
import pytest_asyncio

# # Add the parent directory to sys.path to make src importable
# sys.path.insert(0, str(Path(__file__).parent.parent))

from google.adk.runners import InMemoryRunner
from src.agents.router import root_agent

@pytest.fixture
def runner():
    """Fixture providing configured InMemoryRunner"""
    return InMemoryRunner(
        agent=root_agent,
        app_name="price_alerter_test"
    )

@pytest_asyncio.fixture
async def test_session(runner):
    """Fixture providing test session"""
    session = await runner.session_service.create_session(
        app_name="price_alerter_test",
        user_id="test_user_1",
        session_id="test_session_1"
    )
    return session