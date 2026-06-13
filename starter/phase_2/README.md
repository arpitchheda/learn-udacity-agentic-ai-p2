# Phase 2: Implementing Your Agentic Workflow

Congratulations on reaching Phase 2 of the project! In this phase, you’ll use the agent classes from Phase 1 to implement an agentic workflow.

As you’ve learned, agentic workflows offer greater flexibility compared to traditional automation. Instead of fixed, prescriptive steps, AI agents collaborate to dynamically execute workflow variations.

For this phase, you’ll build a general-purpose agentic workflow for product development project management. Agents will possess domain knowledge (interpreting product specs, defining user stories, features, and engineering tasks). A Technical Program Manager (TPM) persona will conceptually drive this workflow, interacting with specialized agents.

This is not about building a chatbot. You will develop an agentic system that processes a prompt and produces a structured output. You’ll test this with "golden prompts" — realistic inputs a TPM might use.

---

## Workflow Agents Library

1. Locate the `workflow_agents` folder. Ensure it contains the `base_agents.py` file with the code for all agent classes. Confirm you have completed testing these classes as required in Phase 1.
2. You will be working in the `agentic_workflow.py` file in the Phase 2 folder to construct the agentic workflow using the agents from the `workflow_agents.base_agents` module.

---

## Workflow Script Implementation Steps

Follow the `TODO` comments in the `agentic_workflow.py` starter code. Below are detailed instructions for each step:

### TODO 1 — Import Agents

Import `ActionPlanningAgent`, `KnowledgeAugmentedPromptAgent`, `EvaluationAgent`, and `RoutingAgent` from the `workflow_agents.base_agents` module.

### TODO 2 — Load OpenAI API Key

Load your OpenAI API key from environment variables (e.g., using a `.env` file and the `python-dotenv` library) and store it in a variable named `openai_api_key`.

### TODO 3 — Load Product Specification

Load the content of the `Product-Spec-Email-Router.txt` document into a string variable named `product_spec`.

### TODO 4 — Instantiate Action Planning Agent

Instantiate the `ActionPlanningAgent`. The required `knowledge` string (`knowledge_action_planning`) is provided in the starter code.

### TODO 5 — Complete Product Manager Knowledge

The `knowledge_product_manager` string for the Product Manager agent is partially provided. Complete it by appending the `product_spec` content (loaded in TODO 3) to the end of the string. This allows the agent to have the product specification as part of its knowledge.

### TODO 6 — Instantiate Product Manager Knowledge Agent

Instantiate the `KnowledgeAugmentedPromptAgent` for the Product Manager. Use the `persona_product_manager` and the completed `knowledge_product_manager` (from TODO 5) strings provided in the starter code.

### TODO 7 — Instantiate Product Manager Evaluation Agent

Define the `persona` and `evaluation_criteria` for the Product Manager’s Evaluation Agent, then instantiate it. This agent will assess the outputs of the `product_manager_knowledge_agent`.

* **Persona:** `"You are an evaluation agent that checks the answers of other worker agents"`
* **Evaluation Criteria:** `"The answer should be stories that follow the following structure: As a [type of user], I want [an action or feature] so that [benefit/value]."`

Pass the `product_manager_knowledge_agent` as the `agent_to_evaluate` parameter during instantiation.

### TODO 8 — Instantiate Program Manager Agents

First, instantiate the `KnowledgeAugmentedPromptAgent` for the Program Manager using the `persona_program_manager` and `knowledge_program_manager` strings provided in the starter code.

Then instantiate the `EvaluationAgent` for the Program Manager:

* Use the `persona_program_manager_eval` string provided in the starter code.
* Use the following `evaluation_criteria`:

```
"The answer should be product features that follow the following structure: "
"Feature Name: A clear, concise title that identifies the capability\n"
"Description: A brief explanation of what the feature does and its purpose\n"
"Key Functionality: The specific capabilities or actions the feature provides\n"
"User Benefit: How this feature creates value for the user"
```

### TODO 9 — Instantiate Development Engineer Agents

First, instantiate the `KnowledgeAugmentedPromptAgent` for the Development Engineer using the `persona_dev_engineer` and `knowledge_dev_engineer` strings provided in the starter code.

Then instantiate the `EvaluationAgent` for the Development Engineer:

* Use the `persona_dev_engineer_eval` string provided in the starter code.
* Use the following `evaluation_criteria`:

```
"The answer should be tasks following this exact structure: "
"Task ID: A unique identifier for tracking purposes\n"
"Task Title: Brief description of the specific development work\n"
"Related User Story: Reference to the parent user story\n"
"Description: Detailed explanation of the technical work required\n"
"Acceptance Criteria: Specific requirements that must be met for completion\n"
"Estimated Effort: Time or complexity estimation\n"
"Dependencies: Any tasks that must be completed first"
```

### TODO 10 — Instantiate Routing Agent

Instantiate the `RoutingAgent`. Create a list of dictionaries where each dictionary represents a route with the following keys:

* `name` — e.g., `"Product Manager"`
* `description` — what this role is responsible for (e.g., `"Responsible for defining product personas and user stories only. Does not define features or tasks. Does not group stories"`)
* `func` — a lambda or reference to a support function defined in TODO 11 (e.g., `lambda x: product_manager_support_function(x)`)

Create routes for the Product Manager, Program Manager, and Development Engineer. Assign this list to the `agents` attribute of your `routing_agent` instance.

### TODO 11 — Define Support Functions

Define support functions referenced in the `func` field of your routing agent’s routes (e.g., `product_manager_support_function`, `program_manager_support_function`, `development_engineer_support_function`). Each function should:

1. Accept an input query (a step from the action plan).
2. Call the `respond()` method of the corresponding `KnowledgeAugmentedPromptAgent`.
3. Pass the response to the `evaluate()` method of the corresponding `EvaluationAgent`.
4. Return the final validated response from the `’final_response’` key of the evaluation result dictionary.

### TODO 12 — Implement the Main Workflow

This is where the agentic workflow comes together:

1. Use `action_planning_agent.extract_steps_from_prompt()` with the `workflow_prompt` to get a list of workflow steps.
2. Initialize an empty list called `completed_steps`.
3. Iterate through `workflow_steps`. In each iteration:
   * Print the current step.
   * Call `routing_agent.route()` with the current step.
   * Append the result to `completed_steps`.
   * Print the result.
4. After all steps, print the final output of the workflow (the last item in `completed_steps`).

---

## Submission Instructions

Your final submission should include the following:

| Artifact | Description |
|----------|-------------|
| `workflow_agents/base_agents.py` | Fully implemented with all six agent classes (from Phase 1). |
| Phase 1 test scripts | One test script per agent class. |
| Phase 1 output evidence | Screenshots or text files of all seven test script outputs. |
| `agentic_workflow.py` | Completed Phase 2 workflow script. |
| Phase 2 output evidence | Screenshots or text file of the agentic workflow output. |

---

## Project Rubric

### Agent Implementation

| Criteria | Requirements |
|----------|-------------|
| Implement required agent classes with correct structure and initialization. | All six student-implemented agent classes (`DirectPromptAgent`, `AugmentedPromptAgent`, `KnowledgeAugmentedPromptAgent`, `EvaluationAgent`, `RoutingAgent`, `ActionPlanningAgent`) are defined in `workflow_agents/base_agents.py`. Each includes an `__init__` method that correctly initializes necessary attributes. Each class implements a primary public method for its core functionality. |
| Configure agents for correct LLM interaction and API key management. | All agents that interact with an LLM use the `gpt-3.5-turbo` model (except `RoutingAgent` embeddings which use `text-embedding-3-large`). API keys are passed at initialization, not hardcoded. `EvaluationAgent` uses `temperature=0` for evaluation API calls. |
| Implement agent-specific prompt engineering and core logic. | Each agent correctly constructs prompts and logic per requirements: `DirectPromptAgent` (no system prompt), `AugmentedPromptAgent` (persona system prompt), `KnowledgeAugmentedPromptAgent` (persona + knowledge system prompt), `EvaluationAgent` (iterative loop, returns dict), `RoutingAgent` (cosine similarity routing), `ActionPlanningAgent` (step extraction). |

### Agent Testing

| Criteria | Requirements |
|----------|-------------|
| Provide functional test scripts for each implemented agent. | A separate test script for each of the six implemented agents, each importing the class, instantiating it, calling its primary method, and printing output. |
| Submit evidence of successful test script execution. | Outputs (screenshots or text files) for all seven test scripts showing the prompt and the agent’s response. |

### Phase 2 Workflow — Setup and Agent Instantiation

| Criteria | Requirements |
|----------|-------------|
| Implement initial workflow setup. | Correct imports, API key loaded from environment, `product_spec` loaded from `Product-Spec-Email-Router.txt`. |
| Instantiate core workflow agents correctly. | `ActionPlanningAgent`, Product Manager, Program Manager, and Development Engineer `KnowledgeAugmentedPromptAgent` instances correctly created with their respective personas and knowledge. |
| Instantiate Evaluation Agents for each role. | Product Manager, Program Manager, and Development Engineer `EvaluationAgent` instances created with correct personas, evaluation criteria, and worker agents. |
| Instantiate and configure the Routing Agent. | `RoutingAgent` configured with routes for all three roles, each with `name`, `description`, and `func`. |

### Phase 2 Workflow — Logic and Execution

| Criteria | Requirements |
|----------|-------------|
| Implement support functions for routed tasks. | Each support function accepts a query, calls the knowledge agent’s `respond()`, passes the result to the evaluation agent’s `evaluate()`, and returns `final_response`. |
| Implement the main agentic workflow orchestration. | Workflow uses `extract_steps_from_prompt()`, iterates steps, routes each step, collects results in `completed_steps`, and prints the final output. |
| Produce a final, structured output for the Email Router project. | Output includes user stories (`As a [user], I want [action] so that [benefit]`), product features (`Feature Name`, `Description`, `Key Functionality`, `User Benefit`), and engineering tasks (`Task ID`, `Task Title`, `Related User Story`, `Description`, `Acceptance Criteria`, `Estimated Effort`, `Dependencies`). |

### Industry Best Practices

| Criteria | Requirements |
|----------|-------------|
| Write readable, well-commented, modular code. | Descriptive variable/function names in snake_case, class names in PascalCase. Comments or docstrings on complex logic. `base_agents.py` organized into distinct agent classes. `agentic_workflow.py` organized logically (setup → instantiation → support functions → workflow). |

---

## Suggestions to Make Your Project Stand Out

* **Explore different workflow prompts:** Modify `workflow_prompt` in `agentic_workflow.py` to explore different facets of project planning (e.g., `"Define only the key features for the Email Router product"`) and document how the agentic workflow adapts.

* **Extend the Evaluation Agent:** Add more sophisticated criteria or a scoring mechanism for one of the roles (e.g., Product Manager) to produce richer evaluation feedback.

* **Add error handling:** Add basic error handling or logging within `agentic_workflow.py` to make the workflow more robust (e.g., handling API timeouts or empty agent responses).

* **Write a reflection:** In a separate `reflection.md` file, discuss the strengths and limitations of the implemented agentic workflow, and suggest one specific improvement to the agent design or workflow orchestration.