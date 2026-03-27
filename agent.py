"""
AgentDemo - A simple agent using AgentScope
"""
import os
from agentscope import agent
from agentscope.model import OpenAIChatModel

# Create the model
model = OpenAIChatModel(
    model_name="gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY", "your-api-key-here"),
    api_base=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
)

# Create a simple ReAct agent
demo_agent = agent.ReActAgent(
    name="agentdemo",
    model=model,
    sys_prompt="You are a helpful AI assistant. Please answer questions clearly and concisely.",
)


def run_agent(query: str) -> str:
    """Run the agent with a query and return the response."""
    response = demo_agent(query)
    return response


if __name__ == "__main__":
    # Test the agent
    result = run_agent("Hello, what is your name?")
    print(f"Agent response: {result}")