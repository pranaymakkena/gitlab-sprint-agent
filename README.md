# GitLab Sprint Manager

An AI-powered project management agent built using **Google Cloud**, **Gemini**, and **GitLab** that analyzes project issues, prioritizes work, generates sprint plans, and automates GitLab task creation.

## Overview

Software teams spend a significant amount of time reviewing issues, planning sprints, prioritizing bugs, and tracking project progress. GitLab Sprint Manager reduces this overhead by acting as an intelligent project management assistant.

The agent retrieves live project data from GitLab, analyzes issues, generates sprint recommendations, and can automatically create actionable tasks directly within GitLab.

## Features

* Analyze GitLab project issues
* Generate sprint plans
* Prioritize work items
* Identify critical bugs and blockers
* Summarize project status
* Automatically create GitLab issues
* Support AI-powered project management workflows

## Architecture

```text
User Request
      │
      ▼
GitLab Sprint Manager
      │
      ▼
GitLab API Tools
      │
      ├── Read Issues
      ├── Generate Summary
      ├── Create Issues
      └── Sprint Planning
      │
      ▼
GitLab Repository
```

## Tech Stack

### AI

* Gemini
* Vertex AI

### Cloud

* Google Cloud Platform
* Cloud Run
* Secret Manager

### Development

* Python
* GitLab API
* Google Agent Platform
* ADK

## Project Structure

```text
gitlab-sprint-agent/
│
├── .env
├── requirements.txt
├── tools.py
├── app.py
├── agent_demo.py
├── create_task.py
├── sprint_planner.py
├── gemini_sprint.py
├── vertex_test.py
└── LICENSE
```

## How It Works

### Step 1: Read GitLab Issues

The agent retrieves all active project issues directly from GitLab.

Example:

```text
Fix login page crash
Fix profile upload bug
Add dark mode
Update README
```

### Step 2: Analyze Project Status

The agent categorizes issues based on priority and project impact.

Example:

```text
HIGH PRIORITY
- Fix login page crash
- Fix profile upload bug

MEDIUM PRIORITY
- Add dark mode

LOW PRIORITY
- Update README
```

### Step 3: Generate Sprint Plan

The agent creates recommendations for the next sprint.

Example:

```text
Sprint Goal:
Improve platform stability and user experience.

High Priority:
- Fix login page crash
- Fix profile upload bug
```

### Step 4: Create GitLab Tasks

The agent can automatically create GitLab issues for sprint goals and follow-up tasks.

Example:

```text
Sprint Goal: Resolve critical login and upload bugs
```

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/gitlab-sprint-manager.git
cd gitlab-sprint-manager
```

### Create Virtual Environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file:

```env
GITLAB_TOKEN=YOUR_GITLAB_TOKEN
PROJECT_ID=YOUR_PROJECT_ID
```

## Usage

### View Project Summary

```bash
python app.py
```

### Generate Sprint Analysis

```bash
python agent_demo.py
```

### Create GitLab Task

```bash
python create_task.py
```

### Test Gemini Integration

```bash
python vertex_test.py
```

### Generate AI Sprint Plan

```bash
python gemini_sprint.py
```

## Example Workflow

```text
User asks agent to analyze repository
          │
          ▼
Agent retrieves GitLab issues
          │
          ▼
Agent prioritizes work
          │
          ▼
Agent generates sprint recommendations
          │
          ▼
Agent creates GitLab issue automatically
```

## Challenges

* Integrating project management workflows with AI agents
* Managing authentication securely
* Designing multi-step task execution workflows
* Automating sprint planning using repository data

## Accomplishments

* Built a GitLab-integrated AI agent
* Automated sprint planning workflows
* Enabled automatic GitLab issue creation
* Implemented project status analysis
* Demonstrated multi-step agent behavior

## Future Improvements

* Merge request analysis
* Sprint estimation
* Team workload balancing
* Calendar integration
* Slack notifications
* Advanced Gemini-powered planning
* Automated project health reporting

## License

This project is licensed under the MIT License.

See the LICENSE file for details.

## Authors

Pranay Makkena  
Shwethan Kumar Anumalla  

Built for AI Agent and Google Cloud hackathon challenges.
