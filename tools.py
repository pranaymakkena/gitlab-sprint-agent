import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("GITLAB_TOKEN")
PROJECT_ID = os.getenv("PROJECT_ID")

HEADERS = {
    "PRIVATE-TOKEN": TOKEN
}

def list_issues():
    url = f"https://gitlab.com/api/v4/projects/{PROJECT_ID}/issues"
    r = requests.get(url, headers=HEADERS)

    return {
        "issue_count": len(r.json()),
        "issues": [
            {
                "title": i["title"],
                "state": i["state"]
            }
            for i in r.json()
        ]
    }

def create_issue(title):
    url = f"https://gitlab.com/api/v4/projects/{PROJECT_ID}/issues"

    r = requests.post(
        url,
        headers=HEADERS,
        data={"title": title}
    )

    return r.json()

def project_summary():
    issues = list_issues()

    return {
        "total_issues": issues["issue_count"],
        "open_issues": len(
            [i for i in issues["issues"] if i["state"] == "opened"]
        )
    }
