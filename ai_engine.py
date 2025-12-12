import json
from git_utils import get_changed_files
from ai_commit import generate_commit_message

def get_repo_state():
    """
    Returns a structured snapshot of the repository.
    """
    files = get_changed_files()
    file_info = []

    for f in files:
        file_info.append({
            "path": f,
            "ext": f.split(".")[-1],
            "folder": f.split("/")[0] if "/" in f else ""
        })

    return {
        "changed_files": files,
        "file_info": file_info
    }

def ai_generate_commit_plan(state, llm):
    """
    Uses LLM to generate a commit plan based on repo state.
    Returns structured JSON:
    {
        "plan": [
            {
                "group_name": "Backend",
                "files": ["api/user.py"],
                "commit_message": "Fix backend API"
            }
        ],
        "explanation": "AI reasoning"
    }
    """
    # Convert repo state to JSON for LLM input
    repo_json = json.dumps(state["file_info"], indent=2)

    # Prompt for LLM
    prompt = f"""
You are a Git Expert AI. Analyze these changed files and group them logically
for commits. Create a plan where each group has files and commit message.

Repository files:
{repo_json}

Output JSON like:
{{
  "plan": [
    {{
      "group_name": "Backend",
      "files": ["api/user.py"],
      "commit_message": "Fix backend API"
    }}
  ],
  "explanation": "AI reasoning about grouping"
}}
"""

    # Call the LLM (replace with actual model call)
    response = llm(prompt)  # Returns JSON string

    # Convert JSON string to Python dict
    try:
        plan = json.loads(response)
    except Exception as e:
        print("Error parsing AI response:", e)
        plan = {"plan": [], "explanation": "Failed to parse AI output."}

    return plan
