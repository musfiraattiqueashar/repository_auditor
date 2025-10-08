# Repository Health Auditor

An AI-powered GitHub repository analysis tool that provides comprehensive health assessments using direct GitHub API access. Built with Google's Agent Development Kit (ADK) and GitHub Model Context Protocol (MCP) for intelligent, real-time repository analysis.

## What It Does

**Input:** Any GitHub repository URL → **AI Analysis:** Multi-agent system with GitHub MCP → **Output:** Comprehensive health report

**Key Capabilities:**
- 🔍 **Direct GitHub Analysis** - No cloning required, analyzes repositories via GitHub API
- 🤖 **AI-Powered Insights** - Uses Gemini 2.0 Flash for intelligent code analysis  
- 📊 **Multi-Dimensional Assessment** - Code quality, activity patterns, community health, security posture
- 🌐 **Works on ANY GitHub Repository** - Public repos, your private repos, organization repos
- ⚡ **Real-Time Analysis** - Always analyzes the latest version
- 📈 **Comprehensive Scoring** - Overall health score with detailed breakdowns

## Features

### 🔍 **Advanced Code Quality Analysis**
- **File Length Assessment** - Identifies files that should be split for maintainability
- **Technical Debt Detection** - Finds TODO, FIXME, HACK, XXX markers with context
- **Code Complexity Analysis** - Detects deeply nested code and structural issues
- **Documentation Coverage** - Assesses code documentation quality
- **Dependency Analysis** - Evaluates project dependencies and outdated packages

### 📊 **Repository Intelligence** 
- **Activity Monitoring** - Commit frequency, contributor analysis, development velocity
- **Community Health** - Issue management, PR practices, response times
- **Project Maturity** - Age assessment, evolution patterns, release practices
- **Security Posture** - Branch protection, CI/CD presence, security policies

### 🚀 **GitHub MCP Integration**
- **Direct API Access** - No local cloning required
- **Real-Time Data** - Always analyzes current repository state  
- **Rate Limit Aware** - Intelligent request management
- **Private Repository Support** - Works with your authenticated repositories

### 🤖 **AI-Powered Analysis**
- **Contextual Understanding** - AI agents provide meaningful insights
- **Actionable Recommendations** - Specific improvement suggestions
- **Risk Assessment** - Identifies sustainability and maintenance risks
- **Comprehensive Reporting** - Structured JSON output with detailed findings

## Installation

### Prerequisites
- Python 3.10+
- Node.js 16+ (for GitHub MCP server)
- Google API Key (for Gemini AI)
- GitHub Personal Access Token

### Setup

```bash
# 1. Clone this repository
git clone https://github.com/musfiraattiqueashar/repository_auditor.git
cd repository_auditor

# 2. Set up Python environment
python -m venv .venv
.venv\Scripts\Activate.ps1  # Windows
# or
source .venv/bin/activate   # macOS/Linux

# 3. Install Python dependencies
pip install -r requirements.txt

# 4. Install GitHub MCP server
npm install -g @modelcontextprotocol/server-github

# 5. Set up environment variables
# Create .env file in the agents/ directory
# Add your API keys (see Configuration section)

# 6. Configure your target repository
# Edit config.yaml with the repository you want to analyze
```

## Configuration

### 1. Environment Variables (`agents/.env`)

```bash
# Google API Key (required for Gemini AI)
GOOGLE_API_KEY=your_google_api_key_here

# GitHub Personal Access Token (required for repository access)
GITHUB_PERSONAL_ACCESS_TOKEN=your_github_token_here
```

**Getting API Keys:**
- **Google API Key**: [Google AI Studio](https://makersuite.google.com/app/apikey)
- **GitHub Token**: [GitHub Settings](https://github.com/settings/personal-access-tokens/new)
  - Required permissions: `Contents (read)`, `Metadata (read)`, `Pull requests (read)`, `Issues (read)`

### 2. Repository Configuration (`config.yaml`)

```yaml
# Target repository (format: owner/repo)
github_repo: "microsoft/vscode"
github_token: "${GITHUB_TOKEN}"

# Analysis settings
analysis:
  max_files_to_scan: 100  # Prevent API rate limiting
  file_types: [".py", ".js", ".ts", ".go", ".java", ".cpp", ".rs", ".md"]
  skip_directories: ["node_modules", ".git", "dist", "build"]

# Quality thresholds
checkers:
  file_length:
    max_lines: 500  # Files longer than this trigger warnings
  
  todo:
    patterns: ["TODO", "FIXME", "HACK", "XXX", "BUG", "OPTIMIZE"]
```

## Usage

### Quick Start

```bash
# 1. Activate your environment
.venv\Scripts\Activate.ps1

# 2. Ensure environment variables are set in agents/.env

# 3. Run the orchestrator agent
adk run agents/orchestrator.py

# Or use manual runner (if available)
python manual_runner.py
```

### Running Individual Agents

You can run specific analysis agents independently:

```bash
# Run Activity Agent only
adk run agents/sub_agents/code_quality_checker/activity_agent.py

# Run Code Quality Agent only
adk run agents/sub_agents/code_quality_checker/code_quality_agent.py

# Run Documentation Checker only
adk run agents/sub_agents/code_quality_checker/documentation_checker.py

# Run Dependency Agent only
adk run agents/sub_agents/code_quality_checker/dependency_agent.py
```

### Analyzing Different Repositories

Edit `config.yaml` to change the target repository:

```yaml
# Examples:
github_repo: "facebook/react"        # Analyze React
github_repo: "microsoft/vscode"      # Analyze VS Code  
github_repo: "yourusername/yourrepo" # Analyze your repository
```

### What Happens During Analysis

The tool will:
1. **Connect to GitHub** via MCP server (no cloning needed)
2. **Run AI Agents** (parallel or sequential):
   - **Code Quality Agent**: Analyzes file structure, TODOs, complexity
   - **Activity Agent**: Assesses commit patterns, contributor activity, repository health
   - **Documentation Agent**: Evaluates documentation completeness and quality
   - **Dependency Agent**: Checks dependencies, versions, and security
3. **Prioritize Issues**: Ranks findings by severity and impact
4. **Generate Comprehensive Report**: Actionable insights and recommendations

## Example Output

```json
{
  "repository": "microsoft/vscode",
  "analysis_timestamp": "2025-01-03T10:30:00Z",
  "overall_summary": {
    "total_issues": 23,
    "critical_issues": 2,
    "warnings": 15,
    "overall_health_score": 8.5,
    "key_recommendations": [
      "Enable branch protection for main branch",
      "Reduce file sizes in src/vs/editor/ directory",
      "Address 47 TODO markers for technical debt reduction"
    ]
  },
  "code_quality_results": {
    "files_analyzed": 89,
    "file_length_issues": [
      {
        "file": "src/vs/editor/browser/editor.ts",
        "lines": 1247,
        "severity": "warning",
        "recommendation": "Consider splitting this file into smaller modules"
      }
    ],
    "todo_markers": [
      {
        "file": "src/vs/base/common/lifecycle.ts",
        "line": 156,
        "type": "TODO",
        "text": "TODO: implement proper cleanup",
        "context": "dispose() method needs better resource management"
      }
    ],
    "overall_score": 7.8
  },
  "activity_results": {
    "repository": "microsoft/vscode",
    "metadata": {
      "stars": 162847,
      "forks": 28953,
      "watchers": 5234,
      "size_kb": 458932,
      "created_date": "2015-11-18",
      "last_updated": "2025-01-03",
      "primary_language": "TypeScript",
      "license": "MIT"
    },
    "activity": {
      "commits_last_30d": 342,
      "contributors_last_30d": 47,
      "avg_commits_per_week": 78.5,
      "open_issues": 5234,
      "open_prs": 123,
      "issue_response_time": "fast",
      "activity_level": "high",
      "activity_score": 9.2
    },
    "security": {
      "branch_protection": true,
      "ci_cd_pipelines": ["Build", "Tests", "Deploy"],
      "security_policies": true,
      "dependabot_enabled": true,
      "security_score": 9.0
    },
    "maturity": {
      "age_years": 9.2,
      "release_cadence": "frequent",
      "maturity_level": "mature"
    },
    "community": {
      "total_contributors": 1847,
      "active_contributors_30d": 47,
      "diversity": "high",
      "community_engagement": "high",
      "community_guidelines": true
    },
    "sustainability": {
      "bus_factor": 12,
      "maintenance_status": "active",
      "risk_level": "low"
    },
    "overall_health_score": 9.0,
    "summary": "Highly active and mature project with excellent community engagement, strong security practices, and sustainable maintenance."
  },
  "documentation_results": {
    "documentation_score": 8.5,
    "coverage": "high",
    "missing_files": ["CONTRIBUTING.md"],
    "recommendations": ["Add contribution guidelines"]
  },
  "dependency_results": {
    "total_dependencies": 234,
    "outdated_dependencies": 12,
    "security_vulnerabilities": 0,
    "dependency_score": 8.0
  }
}
```

## Project Structure

```
repository_auditor/
├── config.yaml                    # Repository and analysis configuration
├── manual_runner.py              # Manual execution script
├── agents/
│   ├── .env                      # API keys and secrets (gitignored)
│   ├── orchestrator.py           # Main orchestrator agent
│   └── sub_agents/
│       ├── mcp_toolset.py        # Shared GitHub MCP toolset configuration
│       ├── code_quality_checker/
│       │   ├── code_quality_agent.py      # GitHub MCP code analysis
│       │   ├── activity_agent.py          # Repository activity & health analysis  
│       │   ├── documentation_checker.py   # Documentation completeness
│       │   ├── dependency_agent.py        # Dependency analysis
│       │   └── parallell_analysis_agent.py # Parallel execution coordinator
│       ├── prioritiser/
│       │   └── prioritizer_agent.py       # Issue prioritization
│       └── report_agent/
│           └── report_generator.py        # Report generation
├── src/
│   ├── checkers/                 # Traditional file-based checkers (legacy)
│   └── utils/
│       └── config.py            # Configuration management
└── tests/
    └── manual_runner.py         # Test runner
```

## Architecture

### 🤖 AI Agent System
Built on Google's Agent Development Kit (ADK) with Gemini 2.0 Flash LLM:

**Root Agent (Orchestrator)**
- Coordinates the entire analysis workflow
- Manages session state and result aggregation
- Provides high-level repository health assessment

**Specialized Sub-Agents:**

1. **Code Quality Agent** (`code_quality_agent.py`)
   - Direct GitHub MCP integration for file analysis
   - Detects file length issues, complexity, code smells
   - Identifies technical debt markers (TODO, FIXME, etc.)

2. **Activity Agent** (`activity_agent.py`)
   - Repository metadata and statistics
   - Commit patterns and contributor analysis
   - Security posture evaluation (branch protection, CI/CD, Dependabot)
   - Community health metrics
   - Sustainability and bus factor assessment

3. **Documentation Agent** (`documentation_checker.py`)
   - Documentation completeness and quality assessment
   - Checks for README, CONTRIBUTING, CODE_OF_CONDUCT, etc.
   - Evaluates inline code documentation

4. **Dependency Agent** (`dependency_agent.py`)
   - Analyzes project dependencies
   - Identifies outdated packages
   - Security vulnerability detection

5. **Parallel Analysis Agent** (`parallell_analysis_agent.py`)
   - Coordinates parallel execution of analysis agents
   - Optimizes performance for large repositories

6. **Prioritizer Agent** (`prioritizer_agent.py`)
   - Ranks issues by severity and impact
   - Generates actionable recommendations

7. **Report Generator** (`report_generator.py`)
   - Aggregates all analysis results
   - Creates comprehensive health reports

### 🔌 GitHub MCP Integration

The project uses a shared MCP toolset (`sub_agents/mcp_toolset.py`) that provides:
- **Direct API Access**: No local repository cloning required
- **Real-Time Analysis**: Always works with latest repository state
- **Rate Limit Management**: Intelligent request batching and throttling
- **Authentication**: Secure token-based GitHub API access via `GITHUB_PERSONAL_ACCESS_TOKEN`

Available GitHub MCP tools:
- `github_get_repository_info` - Repository metadata
- `github_list_repository_contents` - File tree structure  
- `github_get_file` - Individual file contents
- `github_list_commits` - Commit history
- `github_list_issues` - Issue tracking
- `github_get_pull_requests` - PR analysis
- `github_search_repositories` - Repository search
- `github_create_or_update_file` - File operations (if needed)

### 🏗️ Multi-Dimensional Analysis
1. **Code Quality**: File structure, complexity, technical debt markers
2. **Repository Activity**: Commit frequency, contributor patterns, velocity
3. **Community Health**: Issue management, PR practices, engagement metrics
4. **Project Maturity**: Age, evolution patterns, maintenance sustainability
5. **Security Posture**: Branch protection, CI/CD, security policies, Dependabot
6. **Documentation**: Completeness, quality, inline documentation
7. **Dependencies**: Package versions, outdated dependencies, vulnerabilities

### 📊 Intelligent Scoring
Each dimension receives a 0-10 score with detailed breakdowns:
- **Weighted Aggregation**: Different aspects weighted by importance
- **Contextual Assessment**: Scores adjusted based on project type and size
- **Actionable Insights**: Specific recommendations for improvement

## Extending the System

### Add a New Analysis Agent

Create a new agent in `agents/sub_agents/`:

```python
from google.adk.agents import LlmAgent
from src.utils.config import config
from ..mcp_toolset import tools  # Use shared MCP toolset

your_agent = LlmAgent(
    name="YourAnalysisAgent",
    model="gemini-2.0-flash",
    description="Brief description of what this agent does",
    tools=tools,  # Shared GitHub MCP tools
    instruction=f"""
You are a specialized analyzer for [your domain].

Analyze the repository: {config.get('github_repo', 'Not specified')}

Your analysis should focus on:
1. [Specific analysis area]
2. [Key metrics to evaluate]
3. [Output format]

Use GitHub MCP tools to gather data and provide insights.

Output your results in JSON format with the key 'your_results'.
""",
    output_key="your_results"
)
```

### Running Custom Agents

```bash
# Run your custom agent
adk run agents/sub_agents/your_custom_agent.py
```

### Add New Analysis Dimensions

Extend the configuration in `config.yaml`:

```yaml
analysis:
  your_new_dimension:
    enabled: true
    threshold: 0.8
    custom_parameters:
      - param1: value1
      - param2: value2
```

## Use Cases

### 🔍 **Due Diligence & Research**
- **Open Source Evaluation**: Assess library health before adoption
- **Competitive Analysis**: Compare repository quality across similar projects
- **Investment Research**: Evaluate technical health of startup/company repositories

### 👥 **Team & Organization**
- **Code Review Automation**: Pre-screening before human review
- **Onboarding Support**: Help new developers understand codebase health
- **Technical Debt Management**: Track and prioritize technical debt across projects
- **Compliance Checking**: Ensure repositories meet organizational standards

### 📊 **Project Management**
- **Health Monitoring**: Regular automated health checks
- **Release Readiness**: Assess code quality before major releases
- **Maintenance Planning**: Identify repositories needing attention
- **Portfolio Overview**: Get health scores across all your repositories

### 🏗️ **Development Workflow**
- **CI/CD Integration**: Automated quality gates in deployment pipelines
- **Pull Request Analysis**: Quality assessment for incoming changes
- **Refactoring Planning**: Data-driven decisions on what to refactor first

## Roadmap

### ✅ **Completed**
- [x] GitHub MCP server integration for direct API access
- [x] AI-powered multi-agent analysis system
- [x] Real-time repository analysis without cloning
- [x] Comprehensive activity and community health metrics
- [x] Repository maturity and risk assessment
- [x] Security posture evaluation (branch protection, CI/CD, Dependabot)
- [x] Dependency analysis and vulnerability detection
- [x] Documentation completeness checking
- [x] Parallel agent execution for performance optimization

### 🚧 **In Progress**
- [ ] Enhanced security analysis (SAST integration)
- [ ] Performance benchmarking and optimization suggestions
- [ ] Web dashboard for repository portfolio management
- [ ] Historical trend analysis

### 🔮 **Future Enhancements**
- [ ] Integration with additional MCP servers (GitLab, Bitbucket)
- [ ] Custom rule engine for organization-specific standards
- [ ] Automated PR comments with analysis results
- [ ] Integration with project management tools (Jira, Linear)
- [ ] Machine learning models for predictive maintenance insights
- [ ] API endpoints for programmatic access
- [ ] Slack/Teams notifications for health changes
- [ ] Multi-repository comparison and benchmarking

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add your agent/checker/feature
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues or questions, please open a GitHub issue.

## Technical Stack

- **🐍 Python 3.10+** - Core application runtime
- **🤖 Google ADK** - AI agent framework with Gemini 2.0 Flash
- **🔌 GitHub MCP** - Model Context Protocol for GitHub API integration
- **📊 YAML Configuration** - Simple, readable configuration management
- **🔑 Environment Variables** - Secure API key management in `agents/.env`
- **📡 Real-time API** - Direct GitHub API access without local storage

## Performance & Limitations

- **Rate Limits**: 5,000 GitHub API requests/hour (authenticated)
- **Repository Size**: Optimized for repositories up to 10,000 files
- **Analysis Speed**: ~2-5 minutes for medium repositories (1,000-5,000 files)
- **Memory Usage**: ~100-500MB during analysis
- **Supported Repositories**: Public repos (any), Private repos (with valid token access)

## Troubleshooting

### Common Issues

1. **MCP Server Connection Error**
   ```bash
   # Ensure GitHub MCP server is installed
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Authentication Failed**
   - Verify `GITHUB_PERSONAL_ACCESS_TOKEN` is set in `agents/.env`
   - Check token has required permissions

3. **API Rate Limit Exceeded**
   - Reduce `max_files_to_scan` in `config.yaml`
   - Use authenticated requests (provide GitHub token)

4. **Agent Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version: `python --version` (requires 3.10+)

---

**Built with Python + Google ADK + GitHub MCP | AI-Powered, Real-Time, Comprehensive**