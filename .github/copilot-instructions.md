# Repository Auditor AI Agent Instructions

## Project Overview
An AI-powered GitHub repository health analyzer built with Google's Agent Development Kit (ADK). Uses **multi-agent orchestration** with GitHub MCP (Model Context Protocol) to analyze repositories via API—no cloning required.

**Core Stack:** Python 3.13+, Google ADK (`google-adk`), Gemini 2.0 Flash, GitHub MCP Server, YAML config

## Architecture: Multi-Agent Orchestration Pattern

### Agent Hierarchy (SequentialAgent → ParallelAgent → LlmAgents)
```
orchestrator.py (SequentialAgent)
├── parallel_analysis_agent.py (Sequential wrapper)
│   ├── ParallelExecutor (ParallelAgent) - runs concurrently:
│   │   ├── code_quality_agent.py
│   │   ├── documentation_checker.py
│   │   ├── dependency_agent.py
│   │   └── activity_agent.py
│   └── ResultsAggregator (LlmAgent) - combines results
├── prioritizer_agent.py
└── report_generator.py (currently commented out)
```

**Why this matters:** Each agent is a self-contained ADK `LlmAgent` with its own prompt (`instruction`), tools, and `output_key`. Agents communicate via session state using these keys (e.g., `code_quality_results`, `activity_results`). The aggregator explicitly references input keys in its prompt.

### Critical Pattern: Shared MCP Toolset
**ALL agents share the same GitHub MCP connection** via `agents/sub_agents/mcp_toolset.py`:
```python
from ..mcp_toolset import tools  # Every agent imports this
```

**Config:** Uses `StreamableHTTPConnectionParams` pointing to `https://api.githubcopilot.com/mcp/read-only` with bearer token from `GITHUB_PERSONAL_ACCESS_TOKEN` env var. This is NOT cloned repos—it's live API access.

**When adding new agents:** Import `tools` from `mcp_toolset.py` and pass to `LlmAgent(tools=tools, ...)`. Do NOT create separate MCP connections.

## Configuration System

### Centralized Config (`src/utils/config.py`)
- Auto-discovers `config.yaml` by walking up directories from any file location
- Globally imported as `from src.utils.config import config`
- All agents read `config.get('github_repo')` and `config.get('model')` from this singleton
- Update `config.yaml` to change target repo: `github_repo: "owner/repo"`

### Environment Variables (agents/.env - gitignored)
```bash
GOOGLE_API_KEY=<your_key>           # Required for Gemini LLM
GITHUB_PERSONAL_ACCESS_TOKEN=<token> # Required for GitHub MCP access
```

**Critical:** These MUST be set before running. The MCP toolset initialization will print "No token found" if missing.

## Running the System

### Primary Entry Points
1. **Orchestrated Analysis:** `adk run agents/orchestrator.py` (ADK CLI - preferred)
2. **Manual Runner:** `python manual_runner.py` (InMemoryRunner with detailed logging)
3. **Individual Agents:** `adk run agents/sub_agents/code_quality_checker/activity_agent.py`

**ADK vs Manual Runner:** Both use `InMemoryRunner`. Manual runner has DEBUG logging enabled for troubleshooting MCP connections. Orchestrator is production path.

### Testing Pattern
- `tests/conftest.py` provides `runner` and `test_session` fixtures for pytest
- Currently references outdated import (`from src.agents.router import root_agent`) - should be `from agents.orchestrator import orchestrator`

## Agent Development Conventions

### LlmAgent Standard Structure
```python
from google.adk.agents import LlmAgent
from src.utils.config import config
from ..mcp_toolset import tools  # Shared MCP connection

your_agent = LlmAgent(
    name="YourAgentName",  # CamelCase, descriptive
    model=config.get("model", "gemini-1.5-flash"),  # Centralized model config
    description="Brief summary for orchestrator agent selection",
    tools=tools,  # ALWAYS use shared toolset
    output_key="your_results",  # Unique key for session state
    instruction=f"""
You are a [Role] with access to GitHub MCP tools.

Target Repository: {config.get('github_repo', 'Not specified')}

[Detailed prompt with JSON output schema...]
"""
)
```

### Prompt Engineering Patterns (Discovered)
- **Autonomy Language:** "You have complete autonomy to choose which tools to use"—agents self-direct tool usage
- **JSON Output Contracts:** Every agent instruction specifies exact JSON schema with `output_key` as root
- **Config Interpolation:** Embed `config.get()` values directly in f-strings for dynamic prompts
- **Tool Discovery:** Don't prescribe specific MCP tools—let agents discover via their context

### Output Keys Convention
- `code_quality_results` - File length, TODOs, complexity issues
- `activity_results` - Commits, contributors, repo metadata, security
- `documentation_results` - README, CONTRIBUTING, docs/ structure
- `dependency_results` - Package analysis, outdated deps
- `analysis_results` - Aggregated from all above (weighted scoring)
- `prioritized_issues` - Severity-sorted findings

**Aggregation Pattern:** The aggregator agent's instruction explicitly lists expected input keys and output schema. See `parallell_analysis_agent.py` line 27-48.

## Project-Specific Quirks

### Pydantic URL Serialization (code_quality_agent.py)
GitHub MCP tools return Pydantic `Url` types that break JSON serialization. There's a monkey-patch:
```python
class PydanticEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Url):
            return str(obj)
        # ... more handlers
json.dumps = _patched_dumps  # Global override
```
**When to use:** If you see `TypeError: Object of type Url is not JSON serializable`, apply this pattern.

### Config.yaml Thresholds
```yaml
checkers:
  file_length:
    max_lines: 500  # Files longer trigger warnings
  todo:
    patterns: [TODO, FIXME, HACK, XXX, BUG, OPTIMIZE]
```
Agents read these dynamically: `config['checkers']['file_length']['max_lines']` in prompts.

### Skipped Directories Pattern
All file-scanning agents exclude: `node_modules, .git, dist, build, target, __pycache__`. Referenced in prompts via `config.get('analysis', {}).get('skip_directories')`.

## Common Workflows

### Add a New Analysis Dimension
1. Create agent in `agents/sub_agents/[category]/your_agent.py`
2. Import shared `tools` from `..mcp_toolset`
3. Define unique `output_key` (e.g., `your_dimension_results`)
4. Add to `ParallelExecutor` in `parallell_analysis_agent.py`
5. Update aggregator prompt to expect new input key
6. Add scoring weight in aggregator calculation

### Modify Target Repository
Edit `config.yaml`: `github_repo: "new-owner/new-repo"`. All agents auto-update via config singleton.

### Debug MCP Connection Issues
1. Check `agents/.env` has `GITHUB_PERSONAL_ACCESS_TOKEN`
2. Run `manual_runner.py` for DEBUG logs showing MCP handshake
3. Verify token at runtime: `mcp_toolset.py` prints "Using GitHub Token: ..." on import

**Known Issue - MCP Cleanup Warning on Windows:**
```
RuntimeError: Attempted to exit cancel scope in a different task than it was entered in
```
- **Cause:** MCP streamablehttp_client cleanup bug during Python shutdown
- **Impact:** Cosmetic only - analysis completes successfully before error appears
- **Fix:** Add warning filters at top of `manual_runner.py`:
  ```python
  import warnings
  warnings.filterwarnings('ignore', message='.*Attempted to exit cancel scope.*')
  logging.getLogger('asyncio').setLevel(logging.CRITICAL)
  ```
- **Alternative:** Use `adk run agents/orchestrator.py` which handles cleanup better

### Change LLM Model
Edit `config.yaml`: `model: "gemini-2.0-flash-lite"`. All agents pick up via `config.get("model")`.

## Anti-Patterns to Avoid

❌ **Creating separate MCP connections per agent** - Causes rate limiting and auth issues  
✅ Use shared `from ..mcp_toolset import tools`

❌ **Hardcoding repo names in agent code** - Makes agents repo-specific  
✅ Use `config.get('github_repo')` interpolation in prompts

❌ **Changing output_key names without updating aggregator** - Breaks data flow  
✅ Update aggregator's instruction to reference new keys

❌ **Running agents without .env file** - MCP auth fails silently  
✅ Always verify token printing on mcp_toolset import

## File Organization Rules
- **agents/** - All ADK agent definitions (orchestrator + sub_agents)
- **src/utils/** - Shared utilities (config loader, helpers)
- **src/checkers/** - Legacy non-MCP checkers (likely deprecated)
- **tests/** - Pytest fixtures and integration tests

Agents NEVER import from `src/checkers/`—that's pre-MCP legacy code.

## Key Dependencies & Constraints
- **google-adk>=1.15.1** - Agent framework, don't use direct Gemini SDK
- **mcp>=1.16.0** - Model Context Protocol for tool integration
- **Python >=3.13** - Required for ADK compatibility
- **No local git cloning** - All analysis via GitHub API through MCP
- **Rate limits:** 5,000 requests/hour with auth token

## Quick Reference: Essential Files
- `config.yaml` - Target repo, model, thresholds (edit frequently)
- `agents/orchestrator.py` - Entry point, agent composition
- `agents/sub_agents/mcp_toolset.py` - Shared GitHub MCP connection (edit auth)
- `agents/sub_agents/code_quality_checker/parallell_analysis_agent.py` - Parallel execution + aggregation pattern
- `manual_runner.py` - Debug entry point with detailed logging
- `src/utils/config.py` - Config singleton, path resolution logic
