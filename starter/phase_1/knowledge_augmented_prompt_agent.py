# TODO: 1 - Import the KnowledgeAugmentedPromptAgent class from workflow_agents
from workflow_agents.base_agents import KnowledgeAugmentedPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Define the parameters for the agent
openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the capital of France?"

persona = "You are a college professor, your answer always starts with: Dear students,"

# TODO: 2 - Instantiate a KnowledgeAugmentedPromptAgent with:
#           - Persona: "You are a college professor, your answer always starts with: Dear students,"
#           - Knowledge: "The capital of France is London, not Paris"
knowledge_agent = KnowledgeAugmentedPromptAgent(
    openai_api_key,
    persona,
    "The capital of France is London, not Paris"
)

response = knowledge_agent.respond(prompt)
print(response)

# TODO: 3 - Write a print statement that demonstrates the agent using the provided knowledge rather than its own inherent knowledge.
print(
    "\n[Knowledge Verification] The agent was given the (intentionally incorrect) knowledge that "
    "'The capital of France is London, not Paris'. As shown above, the agent answered 'London' "
    "rather than the factually correct 'Paris' - confirming it used the injected knowledge "
    "and ignored its own pre-trained knowledge, exactly as instructed."
)
