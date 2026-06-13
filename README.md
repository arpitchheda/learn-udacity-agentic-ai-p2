# AI-Powered Agentic Workflow for Project Management

In this repo, you will find all the files and instructions required to complete the project. You can find more information about the project inside the Udacity Classroom.

## Getting Started

The project needs to be completed in two phases and you will find starter code for both the phases inside the `starter` folder in this repo.

| Phase | Description | Location |
|-------|-------------|----------|
| [Phase 1 — Building Your Agent Library](starter/phase_1/README.md) | Implement six reusable agent classes and validate each with a standalone test script. | `starter/phase_1/` |
| [Phase 2 — Implementing Your Agentic Workflow](starter/phase_2/README.md) | Use the Phase 1 agent library to build a multi-step product management workflow. | `starter/phase_2/` |

## Repository Structure

```
project/
├── starter/
│   ├── phase_1/
│   │   ├── workflow_agents/
│   │   │   ├── __init__.py
│   │   │   └── base_agents.py          ← agent implementation file
│   │   ├── direct_prompt_agent.py
│   │   ├── augmented_prompt_agent.py
│   │   ├── knowledge_augmented_prompt_agent.py
│   │   ├── rag_knowledge_prompt_agent.py
│   │   ├── evaluation_agent.py
│   │   ├── routing_agent.py
│   │   └── action_planning_agent.py
│   └── phase_2/
│       ├── workflow_agents/
│       │   ├── __init__.py
│       │   └── base_agents.py          ← copy from Phase 1
│       ├── agentic_workflow.py
│       └── Product-Spec-Email-Router.txt
├── requirements.txt
└── README.md
```

## Dependencies

A `requirements.txt` file has been provided in this repo if you want to work on the project locally. Otherwise, the workspace provided in the Udacity classroom has been configured with all the required libraries.

Install dependencies locally with:

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file inside the `phase_1/` folder (and `phase_2/` folder) containing your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key
```

## Project Instructions

Detailed step-by-step instructions for each phase are in the README files inside the respective phase folders:

- [Phase 1 Instructions](starter/phase_1/README.md)
- [Phase 2 Instructions](starter/phase_2/README.md)

## Submission Instructions

Your final submission should include the following:

1. Completed `base_agents.py` file (from Phase 1).
2. Completed test scripts for each agent class (from Phase 1).
3. Outputs of each agent testing script documented as screenshots or in a text file (from Phase 1).
4. Completed `agentic_workflow.py` (from Phase 2).
5. Output of the agentic workflow documented as screenshots or in a text file (from Phase 2).

## License
[License](../LICENSE.md)
