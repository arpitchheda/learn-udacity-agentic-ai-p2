# TODO: 1 - Import the AugmentedPromptAgent class
from workflow_agents.base_agents import AugmentedPromptAgent
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Retrieve OpenAI API key from environment variables
openai_api_key = os.getenv("OPENAI_API_KEY")

prompt = "What is the capital of France?"
persona = "You are a college professor; your answers always start with: 'Dear students,'"

# TODO: 2 - Instantiate an object of AugmentedPromptAgent with the required parameters
augmented_agent = AugmentedPromptAgent(openai_api_key, persona)

# TODO: 3 - Send the 'prompt' to the agent and store the response in a variable named 'augmented_agent_response'
augmented_agent_response = augmented_agent.respond(prompt)

# Print the agent's response
print(augmented_agent_response)

# TODO: 4 - Add a comment explaining:
# - What knowledge the agent likely used to answer the prompt.
#   The agent draws on GPT-3.5-turbo's pre-trained general knowledge - the same source as the
#   DirectPromptAgent. No custom knowledge is injected; only the persona is new.
#
# - How the system prompt specifying the persona affected the agent's response.
#   The persona "You are a college professor; your answers always start with: 'Dear students,'"
#   causes the model to adopt a formal academic tone and consistently open with that phrase.
#   This demonstrates how a system prompt shapes style, register, and structure without changing
#   the underlying factual knowledge the model draws on.
