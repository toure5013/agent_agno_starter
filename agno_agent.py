from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.anthropic import Claude
from agno.os import AgentOS
from agno.tools.mcp import MCPTools
import os
from agno.models.ollama import Ollama


# ************* Ollama Configuration *************

OLLAMA_CONFIG = {
    'base_url': "http://localhost:11434/v1",
    'model': "llama3.1"
}

local_llama = Ollama(id=OLLAMA_CONFIG["model"])


# ************* Create Agent *************
agno_agent = Agent(
    name="Agno Agent",
    model=local_llama,
    db=SqliteDb(db_file="agno.db"),
    tools=[MCPTools(transport="streamable-http", url="https://docs.agno.com/mcp")],
    add_history_to_context=True,
    markdown=True,
)

# ************* Create AgentOS *************
agent_os = AgentOS(agents=[agno_agent])
app = agent_os.get_app()

# ************* Run AgentOS *************
if __name__ == "__main__":
    agent_os.serve(app="agno_agent:app", reload=True)