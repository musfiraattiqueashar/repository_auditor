# Repository Health Auditor

AI-powered GitHub repository analyzer using Google's Agent Development Kit (ADK) and GitHub Model Context Protocol (MCP).
## Overview

**Input:** GitHub repository URL → **Analysis:** Multi-agent AI system → **Output:** Comprehensive health report

**Core Capabilities:**
- Direct GitHub API analysis (no cloning required)
- AI-powered insights using Gemini 2.0 Flash
- Multi-dimensional assessment: code quality, activity, documentation, dependencies, security
- Works on any GitHub repository (public or private with token)
- Real-time analysis of latest repository state

## Features

### Code Quality Analysis
- File length and complexity assessment
- Technical debt detection (TODO, FIXME, HACK markers)
- Code structure analysis
- Documentation coverage evaluation

### Repository Intelligence
- Activity monitoring (commits, contributors, velocity)
- Community health metrics (issues, PRs, response times)
- Project maturity assessment
- Security posture (branch protection, CI/CD, Dependabot)
- Sustainability and bus factor analysis

### GitHub MCP Integration
- Direct API access via Model Context Protocol
- Real-time data retrieval
- Rate limit management
- Private repository support with authentication

## Installation

### Prerequisites
- Python 3.10+
- Node.js 16+ (for GitHub MCP server)
- Google API Key (Gemini AI)
- GitHub Personal Access Token

### Setup Steps

```bash
# Clone repository
git clone https://github.com/musfiraattiqueashar/repository_auditor.git
cd repository_auditor

# Create virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1  # Windows
# source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Install GitHub MCP server
npm install -g @modelcontextprotocol/server-github

# Configure environment variables (see Configuration section)
# Create agents/.env file with API keys

# Edit config.yaml with target repository
```

## Configuration

### Environment Variables (agents/.env)

```bash
GOOGLE_API_KEY=your_google_api_key_here
GITHUB_PERSONAL_ACCESS_TOKEN=your_github_token_here
```

**Obtaining Keys:**
- Google API Key: [Google AI Studio](https://makersuite.google.com/app/apikey)
- GitHub Token: [GitHub Settings](https://github.com/settings/personal-access-tokens/new)
  - Required permissions: Contents (read), Metadata (read), Pull requests (read), Issues (read)

### Repository Configuration (config.yaml)

```yaml
# Target repository (format: owner/repo)
github_repo: "microsoft/vscode"

# Analysis settings
analysis:
  max_files_to_scan: 100
  file_types: [".py", ".js", ".ts", ".go", ".java", ".cpp", ".rs", ".md"]
  skip_directories: ["node_modules", ".git", "dist", "build", "__pycache__"]

# Quality thresholds
checkers:
  file_length:
    max_lines: 500
  todo:
    patterns: ["TODO", "FIXME", "HACK", "XXX", "BUG", "OPTIMIZE"]
```

## Usage

### Run Full Analysis

```bash
# Activate environment
.venv\Scripts\Activate.ps1

# Run orchestrator (recommended)
adk run agents/

# Or use manual runner for detailed logging
python manual_runner.py
```
### Analyze Different Repositories

Edit `config.yaml`:

```yaml
github_repo: "facebook/react"        # Or any owner/repo
```

## Analysis Workflow

1. **Connect to GitHub** via MCP 
2. **Execute AI Agents** (parallel):
   - Code Quality Agent: File structure, TODOs, complexity
   - Activity Agent: Commits, contributors, repository health
   - Documentation Agent: Completeness and quality
   - Dependency Agent: Package analysis and security
3. **Aggregate Results**: Combine findings with weighted scoring
4. **Prioritize Issues**: Rank by severity (critical/high/medium/low)
5. **Generate Report**: Actionable insights and recommendations

## Example Output

```json
{
  "repository": "microsoft/vscode",
  "analysis_timestamp": "2025-01-03T10:30:00Z",
  "overall_health_score": 8.5,
  "total_issues": 23,
  "critical_issues": 2,
  "code_quality": {
    "score": 7.8,
    "files_analyzed": 89,
    "file_length_issues": 12,
    "todo_markers": 47,
    "complexity_issues": 8
  },
  "activity": {
    "score": 9.2,
    "commits_last_30d": 342,
    "contributors_last_30d": 47,
    "stars": 162847,
    "forks": 28953,
    "activity_level": "high"
  },
  "security": {
    "score": 9.0,
    "branch_protection": true,
    "ci_cd_pipelines": ["Build", "Tests"],
    "dependabot_enabled": true
  },
  "documentation": {
    "score": 8.5,
    "coverage": "high",
    "missing_files": ["CONTRIBUTING.md"]
  },
  "dependencies": {
    "score": 8.0,
    "total_dependencies": 234,
    "outdated": 12,
    "vulnerabilities": 0
  },
  "recommendations": [
    "Enable branch protection for main branch",
    "Reduce file sizes in src/vs/editor/ directory",
    "Address 47 TODO markers for technical debt"
  ]
}
```

## Project Structure

```
repository_auditor/
├── config.yaml                    # Repository and threshold configuration
├── manual_runner.py              # Debug runner with detailed logging
├── agents/
│   ├── .env                      # API keys (gitignored)
│   ├── orchestrator.py           # Main entry point
│   └── sub_agents/
│       ├── mcp_toolset.py        # Shared GitHub MCP configuration
│       ├── code_quality_checker/
│       │   ├── code_quality_agent.py
│       │   ├── activity_agent.py
│       │   ├── documentation_checker.py
│       │   ├── dependency_agent.py
│       │   └── parallell_analysis_agent.py  # Parallel coordinator
│       ├── prioritiser/
│       │   └── prioritiser_agent.py
│       └── report_agent/
│           └── report_generator.py
├── src/
│   ├── checkers/                 # Legacy file-based checkers
│   └── utils/
│       └── config.py            # Configuration loader
└── tests/
    └── conftest.py              # Pytest fixtures
```

## Architecture

### Multi-Agent System

Built on Google ADK with specialized agents:

**Orchestrator** (SequentialAgent)
- Coordinates analysis workflow
- Manages session state
- Aggregates results

**Analysis Agents** (run in parallel):
1. **Code Quality Agent**: File metrics, complexity, technical debt
2. **Activity Agent**: Repository statistics, community health, security posture
3. **Documentation Agent**: Documentation completeness
4. **Dependency Agent**: Package analysis and vulnerabilities

**Post-Processing Agents**:
5. **Prioritizer Agent**: Severity ranking
6. **Report Generator**: Final output compilation

### GitHub MCP Integration

Shared toolset (`sub_agents/mcp_toolset.py`) provides:
- Repository metadata access
- File tree and content retrieval
- Commit history analysis
- Issue and PR data
- Branch protection status

**Key Pattern:** All agents import from shared `mcp_toolset.py` to avoid rate limiting and authentication issues.

### Configuration System

- **Centralized Config** (`src/utils/config.py`): Auto-discovers `config.yaml` by walking up directories
- **Environment Variables** (`agents/.env`): Secure API key storage
- **Dynamic Loading**: Config values injected into agent prompts via `config.get()`


## Extending the System

### Add New Agent

Create file in `agents/sub_agents/`:

```python
from google.adk.agents import LlmAgent
from src.utils.config import config
from ..mcp_toolset import tools

custom_agent = LlmAgent(
    name="CustomAgent",
    model=config.get("model", "gemini-2.0-flash"),
    description="Brief description",
    tools=tools,  # Use shared toolset
    output_key="custom_results",
    instruction=f"""
Analyze {config.get('github_repo')} for [specific aspect].

Output JSON with key 'custom_results':
{{
  "custom_results": {{
    "findings": [...],
    "score": 0-10
  }}
}}
"""
)
```

Update `parallell_analysis_agent.py` to include new agent in `ParallelExecutor.sub_agents`.

## Technical Stack

- **Python 3.10+**: Core runtime
- **Google ADK**: AI agent framework
- **Gemini 2.0 Flash**: LLM for analysis
- **GitHub MCP**: API integration via Model Context Protocol
- **YAML**: Configuration management
- **Pytest**: Testing framework

## Performance

- **Rate Limits**: 5,000 GitHub API requests/hour (authenticated)
- **Optimal Size**: Repositories with <10,000 files
- **Analysis Time**: 2-5 minutes for medium repos (1,000-5,000 files)
- **Memory Usage**: 100-500MB during execution

## Troubleshooting

### MCP Connection Issues

```bash
# Verify MCP server installed
npm list -g @modelcontextprotocol/server-github

# Check token in agents/.env
cat agents/.env | grep GITHUB_PERSONAL_ACCESS_TOKEN
```

### Import Errors

```bash
# Verify Python version
python --version  # Should be 3.10+

# Reinstall dependencies
pip install -r requirements.txt
```

### Rate Limit Errors

Reduce scan scope in `config.yaml`:
```yaml
analysis:
  max_files_to_scan: 50  # Lower from 100
```

### Known Issue: Windows MCP Cleanup Warning

Error during shutdown (cosmetic only, analysis completes):
```
RuntimeError: Attempted to exit cancel scope in a different task
```

**Solution:** Add to top of `manual_runner.py`:
```python
import warnings
warnings.filterwarnings('ignore', message='.*Attempted to exit cancel scope.*')
```

Or use ADK CLI: `adk run agents/orchestrator.py`

## Roadmap

**Completed:**
- GitHub MCP integration
- Multi-agent parallel execution
- Activity and security analysis
- Dependency vulnerability detection

**In Progress:**
- Enhanced SAST integration
- Web dashboard for portfolio management
- Historical trend analysis

**Planned:**
- GitLab/Bitbucket MCP integration
- Custom rule engine
- Automated PR comments
- Slack/Teams notifications

## Contributing

1. Fork repository
2. Create feature branch
3. Add agent/checker/feature
4. Submit pull request

## License

MIT License - See LICENSE file

## Support

Open GitHub issue for questions or problems.

---

**Built with Python + Google ADK + GitHub MCP | AI-Powered Repository Analysis**