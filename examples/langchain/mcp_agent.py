"""LangGraph ReAct agent over the Mirai Insights MCP server.

pip install -r requirements.txt
export ANTHROPIC_API_KEY=...          # or swap in any LangChain chat model
export MIRAI_API_KEY=...              # optional; needed only for priced tools
python mcp_agent.py "Profile Mangaung municipality: audit, irregular spend and recent tenders"
"""
import asyncio
import os
import sys

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

SERVER = {
    "mirai": {
        "transport": "streamable_http",
        "url": "https://mcp.mirai-insights.com/mcp",
        **({"headers": {"X-API-Key": os.environ["MIRAI_API_KEY"]}} if os.environ.get("MIRAI_API_KEY") else {}),
    }
}


async def main(question: str) -> None:
    client = MultiServerMCPClient(SERVER)
    tools = await client.get_tools()
    agent = create_react_agent(
        "anthropic:claude-sonnet-4-5",
        tools,
        prompt="Answer with South African public data from the tools and cite each result's attribution block.",
    )
    result = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "What are the repo and prime rates today?"))
