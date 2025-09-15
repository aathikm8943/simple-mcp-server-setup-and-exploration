from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import os
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathServer.py"],
                "transport": "stdio",

            }
        }
    )

    tools = await client.get_tools()
    print("tools from mcp server:", tools)

    model = ChatGroq(model="qwen/qwen3-32b")

    agent = create_react_agent(model, tools)

    math_server_resonse = await agent.ainvoke({
        "messages": [{"role": "user", "content": "What is (2 + 2)*89-356?"}]
    })

    print("math server response:", math_server_resonse["messages"][-1].content)

asyncio.run(main())
