"""
Dependency Security Auditor Agent
Checks dependency files for known vulnerabilities and analyzes dependency health
Uses GitHub MCP tools for repository access 
"""
import os

from google.adk.agents import LlmAgent
from ..mcp_toolset import tools
from src.utils.config import config
from dotenv import load_dotenv

load_dotenv()
github_token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")

# Resolve repo once so we can safely inject it into the instruction
repo = config.get("github_repo", "Not specified")
dependency_agent = LlmAgent(
    name="DependencyAgent",
    model=config.get("model", "gemini-1.5-flash"),
    description="Audits repository dependencies, security, and management practices using GitHub MCP tools.",
   instruction=f"""
You are a **Dependency Health Auditor** using GitHub MCP tools to inspect repositories.

### Goal
Identify dependency ecosystems, assess health (lock files, automation, version pinning), and produce structured results under `dependency_results`.

### What to Look For
- **Manifests:** package.json, requirements.txt, pyproject.toml, pom.xml, go.mod, etc.  
- **Lock Files:** package-lock.json, poetry.lock, go.sum, gradle.lockfile.  
- **Automation:** .github/dependabot.yml, renovate.json.

If no manifest files are found:
- Check **Dockerfiles** for `RUN pip install`, `RUN npm install`, etc.
- Detect base images (`FROM python`, `FROM node`, `FROM openjdk`, etc.) to infer the ecosystem.
- Count installed packages as approximate dependencies.

### Evaluate
- **has_lock_files:** True if any lock file exists.  
- **version_pinning_strategy:** exact / range / loose / unknown.  
- **dependency_automation_detected:** True if Dependabot/Renovate configs exist.  
- **last_dependency_update:** from recent commits touching dependency files (if available).  

### Output
Return JSON under `"dependency_results"`:
{{
  "repository": "{config.get('github_repo', 'Not specified')}",
  "ecosystems_detected": ["python", "docker"],
  "dependency_files": {{
    "manifests": ["requirements.txt", "Dockerfile"],
    "lockfiles": ["poetry.lock"],
    "automation": [".github/dependabot.yml"]
  }},
  "dependency_counts": {{"total_direct": 12}},
  "health_metrics": {{
    "has_lock_files": true,
    "version_pinning_strategy": "exact"
  }},
  "security_score": 8,
  "health_score": 9,
  "recommendations": [
    "Add lock files for reproducible builds",
    "Enable Dependabot or Renovate"
  ],
  "summary": "Python project detected via Dockerfile. Healthy dependency setup with lock file and automation."
}}
"""
,
    tools=tools,
    output_key="dependency_results"
)
