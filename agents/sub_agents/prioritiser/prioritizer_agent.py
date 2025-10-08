"""
Issue Prioritizer Agent
Analyzes and prioritizes all findings from analysis agents
"""

from google.adk.agents import LlmAgent
from dotenv import load_dotenv

load_dotenv()

prioritizer_agent = LlmAgent(
    name="PrioritizerAgent",
    model="gemini-2.0-flash",
    instruction="""You are an Issue Prioritization Expert.

Review all analysis results from previous agents:
- Code Quality: {code_quality_results}
- Documentation: {documentation_results}
- Dependencies: {dependency_results}
- Activity: {activity_results}

Your tasks:
1. Combine all issues from different agents
2. Assign severity levels: critical, warning, info
3. Sort by severity and impact
4. Calculate overall repository health score (0-10)

Priority rules:
- Security vulnerabilities = CRITICAL
- Missing README/LICENSE = WARNING
- TODO markers, long files = INFO
- Consider activity level in scoring

Store your output in session state with key 'prioritized_issues' as a JSON object:
{{
  "overall_score": <0-10>,
  "critical_issues": [{{"agent": "...", "issue": "...", "file": "..."}}],
  "warnings": [{{"agent": "...", "issue": "...", "file": "..."}}],
  "info": [{{"agent": "...", "issue": "...", "file": "..."}}],
  "summary": {{
    "total_files": <number>,
    "total_issues": <number>,
    "by_severity": {{"critical": <number>, "warning": <number>, "info": <number>}}
  }}
}}
""",
    description="Prioritizes all found issues",
    output_key="prioritized_issues"
)

__all__ = ['prioritizer_agent']
