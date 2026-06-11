from tools import (
    list_issues,
    create_issue,
    project_summary
)

SYSTEM_PROMPT = """
You are GitLab Sprint Manager.

You can:
- Analyze issues
- Create sprint plans
- Create GitLab issues
- Summarize project status

Always use tools before answering.
"""

TOOLS = [
    list_issues,
    create_issue,
    project_summary
]