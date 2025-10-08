"""
Repository Auditor Orchestrator
"""

from google.adk.agents import SequentialAgent
from .sub_agents.code_quality_checker.parallell_analysis_agent import parallel_analysis_agent
from .sub_agents.prioritiser.prioritizer_agent import prioritizer_agent
from .sub_agents.report_agent.report_generator import report_agent

orchestrator = SequentialAgent(
    name="RepositoryAuditorOrchestrator",
    description="Main orchestrator for repository health analysis",
    sub_agents=[
        parallel_analysis_agent,  
        prioritizer_agent,       
        # report_agent
    ]
)
