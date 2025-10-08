import os
import sys
import asyncio
import logging
from google.adk.runners import InMemoryRunner
from google.genai import types
from dotenv import load_dotenv

logging.getLogger('google.adk').setLevel(logging.DEBUG)
logging.getLogger('mcp').setLevel(logging.DEBUG)

# Add src directory to path before importing our modules
src_dir = os.path.join(os.path.dirname(__file__), 'src')
src_dir = os.path.abspath(src_dir)
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

# from src.agents.orchestrator import root_agent  # noqa: E402
from agents.orchestrator import root_agent  # noqa: E402
load_dotenv()

# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("Missing GOOGLE_API_KEY")

os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
# Enable debug logging for relevant modules
logging.getLogger('google.adk').setLevel(logging.DEBUG)
logging.getLogger('mcp').setLevel(logging.DEBUG)

APP_NAME = "repository_health_auditor"
USER_ID = "user1"

runner = InMemoryRunner(
    agent=root_agent,
    app_name=APP_NAME
)


async def run_pipeline():
    print("running pipeline")
    # Create session
    session = await runner.session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID
    )
    print(f"Session created: {session.id}\n")
    
    # Run GitHub repository analysis
    content = types.Content(
        role='user',
        parts=[types.Part.from_text(text="Analyze the repository health for: octocat/Hello-World")]
    )

    print("** User: Analyze the repository health for: octocat/Hello-World\n")

    response_count = 0
    async for event in runner.run_async(
        user_id=USER_ID,
        session_id=session.id,
        new_message=content
    ):
        # Debug output - show everything
        # print(f"[DEBUG] Event received: {event}")
        # print(f"[DEBUG] Event type: {type(event)}")
        # print(f"[DEBUG] Event author: {getattr(event, 'author', 'N/A')}")
        # print(f"[DEBUG] Event content: {getattr(event, 'content', 'N/A')}\n")
        
        # Also show nice formatted output
        if event.content and event.content.parts:
            for part in event.content.parts:
                if hasattr(part, 'text') and part.text:
                    response_count += 1
                    print(f"🤖 {event.author}: {part.text}\n")
                elif hasattr(part, 'function_call') and part.function_call:
                    print(f"🔧 {event.author} calling: {part.function_call.name}")
                    if hasattr(part.function_call, 'args'):
                        print(f"   Arguments: {part.function_call.args}\n")
                elif hasattr(part, 'function_response') and part.function_response:
                    print(f"✅ Function result received from: {part.function_response.name}\n")
        await asyncio.sleep(0)
    
    if response_count == 0:
        print("⚠️ No responses received! Check if the agent is configured correctly.")
    
    # Cleanup
    print("\nPipeline completed!")

if __name__ == "__main__":
    asyncio.run(run_pipeline())