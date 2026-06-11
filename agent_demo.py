from tools import list_issues

issues = list_issues()

print("=== AI Sprint Manager ===\n")

high_priority = []
medium_priority = []
low_priority = []

for issue in issues["issues"]:
    title = issue["title"].lower()

    if "bug" in title or "crash" in title:
        high_priority.append(issue["title"])
    elif "feature" in title or "dark mode" in title:
        medium_priority.append(issue["title"])
    else:
        low_priority.append(issue["title"])

print("HIGH PRIORITY")
for i in high_priority:
    print("-", i)

print("\nMEDIUM PRIORITY")
for i in medium_priority:
    print("-", i)

print("\nLOW PRIORITY")
for i in low_priority:
    print("-", i)