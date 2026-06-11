from tools import list_issues, project_summary

def create_sprint_plan():
    summary = project_summary()
    issues = list_issues()

    print("\n=== Sprint Plan ===\n")

    print(f"Open Issues: {summary['open_issues']}")
    print()

    for issue in issues["issues"]:
        print(f"- {issue['title']}")

if __name__ == "__main__":
    create_sprint_plan()