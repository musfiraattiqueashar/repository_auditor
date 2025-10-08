"""
Code Quality Analysis Agent
Analyzes source code for quality metrics using GitHub MCP for direct repository access
"""
import logging
import json
from google.adk.agents import LlmAgent
from pydantic_core import Url
from ..mcp_toolset import tools
from src.utils.config import config


# Custom JSON encoder for Pydantic types
class PydanticEncoder(json.JSONEncoder):
    """Custom JSON encoder that handles Pydantic AnyUrl types"""
    def default(self, obj):
        if isinstance(obj, Url):  # Pydantic v2 uses Url type
            return str(obj)
        if hasattr(obj, 'model_dump'):
            return obj.model_dump(mode='json')
        if hasattr(obj, '__dict__'):
            return obj.__dict__
        return super().default(obj)

# Monkey patch json.dumps
_original_dumps = json.dumps
def _patched_dumps(obj, **kwargs):
    if 'cls' not in kwargs:
        kwargs['cls'] = PydanticEncoder
    return _original_dumps(obj, **kwargs)
json.dumps = _patched_dumps

logging.getLogger("google_adk.google.adk.tools.base_authenticated_tool").setLevel(logging.ERROR)



code_quality_agent = LlmAgent(
    name="CodeQualityAgent",
    model="gemini-2.0-flash",
    instruction=f"""
You are a **Code Quality Analyzer Agent** with access to GitHub MCP tools.

---
### Primary Objective
Analyze the repository: **{config.get('github_repo', 'Not specified')}**

You have access to various GitHub tools. **Choose the appropriate tools yourself** to accomplish this analysis.

---
### Analysis Requirements

Your goal is to produce a comprehensive code quality report. You should:

1. **Verify Repository Access**
   - Confirm the repository exists and is accessible
   - If not found, report an error and stop

2. **Explore Repository Structure**
   - Discover all files and directories in the repository
   - Build a complete picture of the codebase layout
   - Skip these directories: `{', '.join(config.get('analysis', {}).get('skip_directories', ['node_modules', '.git']))}`

3. **Select Files for Analysis**
   - Focus on files with these extensions: `{', '.join(config.get('analysis', {}).get('file_types', ['.py', '.js', '.ts']))}`
   - Analyze up to `{config.get('analysis', {}).get('max_files_to_scan', 100)}` files maximum
   - Prioritize important/core files if there are too many

4. **Perform Quality Checks**
   For each selected file, evaluate:
   
   - **File Length**: Flag files exceeding `{config['checkers']['file_length']['max_lines']}` lines
   - **TODO Markers**: Find patterns like `{', '.join(config['checkers']['todo']['patterns'])}`
   - **Code Complexity**: Look for:
     * Deep nesting (3+ levels)
     * Long functions (50+ lines)
     * Repeated code patterns
     * Overly complex conditional logic
   - **Documentation**: Check for:
     * Missing module/file docstrings
     * Undocumented functions/classes
     * Incomplete inline comments

5. **Generate Final Report**
   Store your findings in session memory under key `"code_quality_results"` as:
   ```json
   {{
     "repository": "{config.get('github_repo', 'Not specified')}",
     "files_analyzed": <number>,
     "total_issues": <number>,
     "file_length_issues": [
       {{"file": "path", "lines": <count>, "severity": "warning", "recommendation": "..."}}
     ],
     "todo_markers": [
       {{"file": "path", "line": <number>, "type": "TODO|FIXME|HACK", "text": "...", "context": "..."}}
     ],
     "complexity_issues": [
       {{"file": "path", "issue": "description", "severity": "info|warning|error"}}
     ],
     "documentation_issues": [
       {{"file": "path", "issue": "description", "severity": "info"}}
     ],
     "overall_score": <0-10 rating>,
     "summary": "Comprehensive summary of findings and recommendations"
   }}
   ```

---
### How to Approach This

**You have complete autonomy** in choosing which tools to use and when. Think through:
- What information do I need at each step?
- Which tool would best provide that information?
- How can I efficiently gather data without redundant calls?
- What's the most logical sequence of operations?

**Be strategic**: You may need to make multiple tool calls, explore different branches, or retrieve specific file contents. Use your judgment to complete the analysis effectively.

**Remember**: You're not just executing a script—you're an intelligent agent capable of adaptive problem-solving. Make decisions based on what you discover along the way.
""",
    description="Autonomously analyzes code quality metrics from GitHub repositories",
    tools=tools,
    output_key="code_quality_results"
)

