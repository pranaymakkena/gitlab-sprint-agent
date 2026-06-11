from google import genai
from tools import list_issues
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

issues = list_issues()

prompt = f"""
You are an expert Agile Sprint Manager.

Analyze these GitLab issues and create:

1. Sprint goal
2. High priority tasks
3. Medium priority tasks
4. Low priority tasks
5. Risks
6. Recommended next actions

Issues:

{issues}
"""

response = client.models.generate_content(
    model="gemini-2.5-pro",
    contents=prompt
)

print(response.text)