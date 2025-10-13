"""
Issue Prioritizer Agent
Analyzes and prioritizes all findings from analysis agents
"""

from google.adk.agents import LlmAgent
from dotenv import load_dotenv

load_dotenv()

prioritiser_agent = LlmAgent(
    name="PrioritiserAgent",
    model="gemini-2.0-flash",
    instruction="""
      You are a Priority Ranking Agent.

      **Input Data**: The following analysis results are available in session state:
      - {{+analysis_results+}}  # This is the aggregated output

      Your task:
      1. Extract all issues from analysis_results.code_quality, analysis_results.dependencies, etc.
      2. Rank them by severity (critical > high > medium > low)
      3. Consider impact on:
        - Security vulnerabilities
        - Code maintainability
        - Documentation gaps
        - Dependency health

      Output JSON with key 'prioritized_issues':
      {{
        "critical": [...],
        "high": [...],
        "medium": [...],
        "low": [...],
        "summary": "..."
      }}
""",
    description="Prioritizes all found issues",
    output_key="prioritized_issues"
)

__all__ = ['prioritiser_agent']
