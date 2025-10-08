"""
Parallel Analysis Agent Orchestrator
Coordinates multiple analysis agents to run concurrently
"""

from google.adk.agents import ParallelAgent, LlmAgent, SequentialAgent
from .code_quality_agent import code_quality_agent
from .documentation_checker import documentation_agent
from .activity_agent import activity_agent
from .dependency_agent import dependency_agent

_parallel_executor = ParallelAgent(
    name="ParallelExecutor",
    sub_agents=[
        code_quality_agent,
        documentation_agent,
        dependency_agent,  
        activity_agent
    ],
    description="Runs specialized analysis agents concurrently"
)

# Aggregator agent that combines parallel results
_aggregator_agent = LlmAgent(
    name="ResultsAggregator",
    model="gemini-2.0-flash",
    instruction="""You are a Results Aggregator. 

Combine all analysis results from parallel agents into a unified structure.

Expected input keys:
- code_quality_results (from code_quality_agent)
- documentation_results (optional, from documentation_agent)
- repository_health_results (optional, from repository_health_agent)
- dependency_results (optional, from dependency_agent)

Create output with key 'analysis_results':
{{
  "code_quality": {{...from code_quality_results...}},
  "documentation": {{...from documentation_results...}},
  "repository_health": {{...from repository_health_results...}},
  "dependencies": {{...from dependency_results if present...}},
  "combined_score": <weighted average: code_quality(30%), docs(20%), health(40%), deps(10%)>,
  "total_issues": <sum across all categories>,
  "analysis_timestamp": "<ISO 8601 timestamp>"
}}

Calculate combined_score as:
- code_quality_score * 0.30
- documentation_score * 0.20  
- repository_health_score * 0.40
- dependency_security_score * 0.10

Ensure all nested data is preserved and properly structured.
""",
    description="Aggregates results from specialized analysis agents",
    output_key="analysis_results"
)

# Sequential wrapper: first parallel execution, then aggregation
parallel_analysis_agent = SequentialAgent(
    name="ParallelAnalysisAgent",
    sub_agents=[
        _parallel_executor,
        _aggregator_agent
    ],
    description="Runs analysis in parallel, then aggregates results"
)


