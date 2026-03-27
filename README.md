# AgentDemo

A simple agent built using [AgentScope](https://github.com/agentscope/agentscope).

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from agent import run_agent

response = run_agent("Your question here")
print(response)
```

## Configuration

Set your OpenAI API key:

```bash
export OPENAI_API_KEY="your-api-key"
```

Or edit `agent.py` directly to set the API key.