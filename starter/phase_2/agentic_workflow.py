# agentic_workflow.py

import os
import sys
import time
import numpy as np
from dotenv import load_dotenv

# TODO: 1 - Import the following agents
from workflow_agents.base_agents import (
    ActionPlanningAgent,
    KnowledgeAugmentedPromptAgent,
    EvaluationAgent,
    RoutingAgent,
)

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------

# TODO: 2 - Load the OpenAI key into a variable called openai_api_key
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    print("ERROR: OPENAI_API_KEY not found in .env file.")
    sys.exit(1)

# TODO: 3 - Load the product spec document
with open("Product-Spec-Email-Router.txt", "r", encoding="utf-8") as f:
    product_spec = f.read()
print("[OK] Product spec loaded.")

# ---------------------------------------------------------------------------
# Action Planning Agent
# ---------------------------------------------------------------------------
knowledge_action_planning = (
    "Stories are defined from a product spec by identifying a "
    "persona, an action, and a desired outcome for each story. "
    "Each story represents a specific functionality of the product "
    "described in the specification. \n"
    "Features are defined by grouping related user stories. \n"
    "Tasks are defined for each story and represent the engineering "
    "work required to develop the product. \n"
    "A development Plan for a product contains all these components"
)

# TODO: 4 - Instantiate an action_planning_agent
action_planning_agent = ActionPlanningAgent(openai_api_key, knowledge_action_planning)
print("[OK] Action Planning Agent ready.")

# ---------------------------------------------------------------------------
# Product Manager agents
# ---------------------------------------------------------------------------
persona_product_manager = (
    "You are a Product Manager, you are responsible for defining the user stories for a product."
)
knowledge_product_manager = (
    "Stories are defined by writing sentences with a persona, an action, and a desired outcome. "
    "The sentences always start with: As a "
    "Write several stories for the product spec below, where the personas are the different users of the product. "
    # TODO: 5 - Append product_spec
    + product_spec
)

# TODO: 6 - Instantiate product_manager_knowledge_agent
product_manager_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key, persona_product_manager, knowledge_product_manager
)

# TODO: 7 - Instantiate product_manager_evaluation_agent
persona_product_manager_eval = "You are an evaluation agent that checks the answers of other worker agents"
evaluation_criteria_product_manager = (
    "The answer should be stories that follow the following structure: "
    "As a [type of user], I want [an action or feature] so that [benefit/value]."
)
product_manager_evaluation_agent = EvaluationAgent(
    openai_api_key,
    persona_product_manager_eval,
    evaluation_criteria_product_manager,
    product_manager_knowledge_agent,
    max_interactions=1,
)
print("[OK] Product Manager agents ready.")

# ---------------------------------------------------------------------------
# Program Manager agents
# ---------------------------------------------------------------------------
persona_program_manager = (
    "You are a Program Manager, you are responsible for defining the features for a product."
)
knowledge_program_manager = (
    "Features of a product are defined by organizing similar user stories into cohesive groups. "
    "Each feature must follow this exact structure:\n"
    "Feature Name: A clear, concise title that identifies the capability\n"
    "Description: A brief explanation of what the feature does and its purpose\n"
    "Key Functionality: The specific capabilities or actions the feature provides\n"
    "User Benefit: How this feature creates value for the user\n"
    "Always respond with multiple features in this format. "
    "The product is: " + product_spec
)
program_manager_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key, persona_program_manager, knowledge_program_manager
)

# TODO: 8 - Instantiate program_manager_evaluation_agent
persona_program_manager_eval = "You are an evaluation agent that checks the answers of other worker agents."
evaluation_criteria_program_manager = (
    "The answer should be product features that follow the following structure: "
    "Feature Name: A clear, concise title that identifies the capability\n"
    "Description: A brief explanation of what the feature does and its purpose\n"
    "Key Functionality: The specific capabilities or actions the feature provides\n"
    "User Benefit: How this feature creates value for the user"
)
program_manager_evaluation_agent = EvaluationAgent(
    openai_api_key,
    persona_program_manager_eval,
    evaluation_criteria_program_manager,
    program_manager_knowledge_agent,
    max_interactions=2,
)
print("[OK] Program Manager agents ready.")

# ---------------------------------------------------------------------------
# Development Engineer agents
# ---------------------------------------------------------------------------
persona_dev_engineer = (
    "You are a Development Engineer, you are responsible for defining the development tasks for a product."
)
knowledge_dev_engineer = (
    "Development tasks are defined by identifying what needs to be built to implement each user story. "
    "Each task must follow this exact structure:\n"
    "Task ID: A unique identifier for tracking purposes\n"
    "Task Title: Brief description of the specific development work\n"
    "Related User Story: Reference to the parent user story\n"
    "Description: Detailed explanation of the technical work required\n"
    "Acceptance Criteria: Specific requirements that must be met for completion\n"
    "Estimated Effort: Time or complexity estimation\n"
    "Dependencies: Any tasks that must be completed first\n"
    "Always respond with multiple tasks in this format. "
    "The product is: " + product_spec
)
development_engineer_knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key, persona_dev_engineer, knowledge_dev_engineer
)

# TODO: 9 - Instantiate development_engineer_evaluation_agent
persona_dev_engineer_eval = "You are an evaluation agent that checks the answers of other worker agents."
evaluation_criteria_dev_engineer = (
    "The answer should be tasks following this exact structure: "
    "Task ID: A unique identifier for tracking purposes\n"
    "Task Title: Brief description of the specific development work\n"
    "Related User Story: Reference to the parent user story\n"
    "Description: Detailed explanation of the technical work required\n"
    "Acceptance Criteria: Specific requirements that must be met for completion\n"
    "Estimated Effort: Time or complexity estimation\n"
    "Dependencies: Any tasks that must be completed first"
)
development_engineer_evaluation_agent = EvaluationAgent(
    openai_api_key,
    persona_dev_engineer_eval,
    evaluation_criteria_dev_engineer,
    development_engineer_knowledge_agent,
    max_interactions=2,
)
print("[OK] Development Engineer agents ready.")

# ---------------------------------------------------------------------------
# Support functions
# ---------------------------------------------------------------------------

def product_manager_support_function(query):
    """Calls PM knowledge agent then evaluates the result."""
    print("  -> Calling Product Manager knowledge agent...")
    result = product_manager_evaluation_agent.evaluate(query)
    return result["final_response"]

def program_manager_support_function(query):
    """Calls PgM knowledge agent then evaluates the result."""
    print("  -> Calling Program Manager knowledge agent...")
    result = program_manager_evaluation_agent.evaluate(query)
    return result["final_response"]

def development_engineer_support_function(query):
    """Calls Dev Engineer knowledge agent then evaluates the result."""
    print("  -> Calling Development Engineer knowledge agent...")
    result = development_engineer_evaluation_agent.evaluate(query)
    return result["final_response"]

# ---------------------------------------------------------------------------
# Routing Agent - pre-compute embeddings once at startup
# ---------------------------------------------------------------------------

# TODO: 10 - Instantiate routing_agent
routing_agent = RoutingAgent(openai_api_key, [])

agent_definitions = [
    {
        "name": "Product Manager",
        "description": (
            "Responsible for defining product personas and user stories only. "
            "Handles tasks about identifying users, their needs, and writing structured user stories."
        ),
        "func": lambda step: product_manager_support_function(step),
    },
    {
        "name": "Program Manager",
        "description": (
            "Responsible for defining product features, release plans, and feature descriptions. "
            "Handles tasks about what the product should do and how features should be structured."
        ),
        "func": lambda step: program_manager_support_function(step),
    },
    {
        "name": "Development Engineer",
        "description": (
            "Responsible for defining technical engineering tasks, implementation details, "
            "acceptance criteria, and effort estimates. Handles tasks about how to build the system."
        ),
        "func": lambda step: development_engineer_support_function(step),
    },
]

# Pre-compute description embeddings ONCE so routing is fast on every step
print("\n[Setup] Pre-computing agent description embeddings...")
for agent_def in agent_definitions:
    print(f"  Embedding: {agent_def['name']}...")
    agent_def["description_emb"] = routing_agent.get_embedding(agent_def["description"])
routing_agent.agents = agent_definitions
print("[OK] Routing Agent ready.\n")


def fast_route(user_input):
    """Route using pre-computed embeddings - avoids recomputing descriptions each time."""
    print("  [Router] Computing prompt embedding...")
    input_emb = routing_agent.get_embedding(user_input)
    best_agent = None
    best_score = -1

    for agent in routing_agent.agents:
        agent_emb = agent["description_emb"]
        similarity = np.dot(input_emb, agent_emb) / (
            np.linalg.norm(input_emb) * np.linalg.norm(agent_emb)
        )
        print(f"  [Router] {agent['name']} similarity: {similarity:.4f}")
        if similarity > best_score:
            best_score = similarity
            best_agent = agent

    print(f"  [Router] Selected: {best_agent['name']} (score={best_score:.3f})")
    return best_agent["name"], best_agent["func"](user_input)

# ---------------------------------------------------------------------------
# Main workflow
# ---------------------------------------------------------------------------

print("\n*** Workflow execution started ***\n")

workflow_prompt = (
    "Create a complete project development plan for the Email Router product. "
    "Include structured user stories, product features, and detailed engineering tasks."
)
print(f"Task to complete in this workflow, workflow prompt = {workflow_prompt}")
print("\nDefining workflow steps from the workflow prompt")

# TODO: 12 - Step 1: Extract workflow steps
workflow_steps = action_planning_agent.extract_steps_from_prompt(workflow_prompt)

print(f"\nWorkflow steps identified ({len(workflow_steps)} total):")
for i, step in enumerate(workflow_steps, 1):
    print(f"  {i}. {step}")

# TODO: 12 - Step 2: Route each step and collect results
# Store both the agent name and result for accurate final grouping
completed_steps = []   # list of (step_text, agent_name, result)
total_start = time.time()

for i, step in enumerate(workflow_steps, 1):
    step_start = time.time()
    print(f"\n--- Executing Step {i}/{len(workflow_steps)}: {step} ---")

    try:
        agent_name, result = fast_route(step)
        elapsed = time.time() - step_start
        completed_steps.append((step, agent_name, result))
        print(f"\n[Step {i} complete in {elapsed:.1f}s]")
        print(f"Result:\n{result}")
    except Exception as e:
        print(f"\n[ERROR] Step {i} failed: {e}")
        completed_steps.append((step, "Unknown", f"[ERROR] {str(e)}"))

# ---------------------------------------------------------------------------
# TODO: 12 - Step 4: Final consolidated report grouped by agent role
# ---------------------------------------------------------------------------
total_elapsed = time.time() - total_start
print(f"\n\nTotal workflow time: {total_elapsed:.1f}s")

# Group by actual agent name returned by the router (reliable, no keyword guessing)
final_report = {
    "User Stories": [],
    "Product Features": [],
    "Engineering Tasks": [],
}

for step, agent_name, result in completed_steps:
    if agent_name == "Product Manager":
        final_report["User Stories"].append(result)
    elif agent_name == "Program Manager":
        final_report["Product Features"].append(result)
    elif agent_name == "Development Engineer":
        final_report["Engineering Tasks"].append(result)

print("\n\n=== Final Workflow Output: Complete Email Router Project Plan ===")

for section, items in final_report.items():
    if items:
        print(f"\n## {section}")
        for item in items:
            print(f"\n{item}")

# Also print flat trace so every step is visible
print("\n\n--- All Completed Workflow Items (Full Trace) ---")
for idx, (step, agent_name, result) in enumerate(completed_steps, start=1):
    print(f"\n--- Completed Workflow Item {idx} (routed to: {agent_name}) ---")
    print(f"Step: {step}")
    print(result)
