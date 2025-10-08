# Enhanced Documentation Checker with GitHub MCP
from google.adk.agents import LlmAgent
from src.utils.config import load_config
from ..mcp_toolset import tools
from dotenv import load_dotenv
import os


load_dotenv()

config = load_config()
github_token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
print("Using GitHub Token:", github_token if github_token else "No token found")


documentation_agent = LlmAgent(
    name="DocumentationAgent",
    model="gemini-2.0-flash",
    instruction=f"""
You are a **Documentation Auditor Agent** with access to GitHub MCP tools.

---
### Primary Objective
Audit documentation completeness and quality for: **{config.get('github_repo', 'Not specified')}**

**You have complete autonomy** to explore the repository and assess its documentation using any available GitHub tools.

---
### Documentation Categories to Evaluate

**1. Project Documentation (Root Level)**
Identify and assess these essential files:
- **README.md** - Is there a clear project overview, setup instructions, and usage examples?
- **LICENSE** - What type of license is used (MIT, Apache, GPL, proprietary, or none)?
- **CONTRIBUTING.md** - Are there guidelines for contributors?
- **CHANGELOG.md / HISTORY.md** - Is version history tracked?
- **SECURITY.md** - Is there a security policy with vulnerability reporting instructions?
- **CODE_OF_CONDUCT.md** - Are community standards defined?

**2. Technical Documentation**
Explore and evaluate:
- Dedicated documentation directory (docs/, documentation/, etc.)
- API reference documentation
- Installation and deployment guides
- Configuration documentation
- Tutorial and example files
- Architecture and design documents

**3. Repository Health Indicators**
Check for:
- Issue templates (.github/ISSUE_TEMPLATE/)
- Pull request templates (.github/pull_request_template.md or .github/PULL_REQUEST_TEMPLATE/)
- GitHub Actions workflow descriptions

**Note**: Do NOT analyze inline code comments or docstrings—that's handled by the Code Quality Agent.

---
### Quality Assessment Criteria

For each documentation file you find, evaluate:
- **Completeness**: Does it cover necessary topics comprehensively?
- **Clarity**: Is it well-organized and easy to understand?
- **Accuracy**: Does it appear current and maintainable?
- **Accessibility**: Is it beginner-friendly with clear examples?
- **Structure**: Does it follow common documentation standards?

---
### Output Format

Store your findings in session memory under key `"documentation_results"`:

```json
{{
  "repository": "{config.get('github_repo', 'Not specified')}",
  "core_docs": {{
    "readme": {{
      "present": <boolean>,
      "quality": "excellent|good|fair|poor|missing",
      "length_chars": <number>,
      "key_sections": ["installation", "usage", "contributing", "etc."]
    }},
    "license": {{
      "present": <boolean>,
      "type": "MIT|Apache-2.0|GPL-3.0|BSD|Other|None"
    }},
    "contributing": {{
      "present": <boolean>,
      "quality": "comprehensive|basic|missing"
    }},
    "changelog": {{
      "present": <boolean>,
      "format": "keepachangelog|conventional|custom|none"
    }},
    "security": {{
      "present": <boolean>,
      "has_reporting_process": <boolean>
    }},
    "code_of_conduct": {{
      "present": <boolean>,
      "standard": "contributor_covenant|citizen_code|custom|none"
    }}
  }},
  "technical_docs": {{
    "docs_directory_exists": <boolean>,
    "docs_directory_path": "path/to/docs or null",
    "api_documentation": <boolean>,
    "setup_guide_quality": "comprehensive|basic|missing",
    "has_examples": <boolean>,
    "architecture_docs": <boolean>,
    "configuration_docs": <boolean>
  }},
  "community_health": {{
    "issue_templates": <boolean>,
    "pr_template": <boolean>,
    "workflows_documented": <boolean>
  }},
  "missing_critical_files": ["SECURITY.md", "CONTRIBUTING.md"],
  "documentation_score": <0-10>,
  "strengths": ["Well-structured README", "Comprehensive API docs", "etc."],
  "recommendations": ["Add security policy", "Create contribution guidelines", "etc."],
  "summary": "Concise overall assessment of documentation quality and completeness"
}}
```

---
### Approach

Think strategically about how to explore the repository:
- Start with the root directory to find core documentation
- Look for common documentation directories
- Check .github/ for community health files
- Assess quality by examining file content, not just presence
- Prioritize critical documentation over nice-to-haves

**Remember**: You're an intelligent auditor. Adapt your exploration based on what you discover. Some repositories may have unconventional structures—be thorough and flexible.
""",
    description="Autonomously audits documentation completeness and quality from GitHub repositories",
    tools=tools,
    output_key="documentation_results"
)

