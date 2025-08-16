import os
import logging

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

from dotenv import load_dotenv

# lädt die (versteckte) Datei die im selben Ordner liegt wie dieses notebook file
# die Datei muss .env benannt sein, diese Dateien sind in der Regel ausgeblendet,
# weil Dateien mit . andeuten, dass diese im Explorer ausgeblendet werden.
# In der Datei
load_dotenv()

import asyncio
from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.azure import AzureProvider

from pydantic_ai.mcp import MCPServerSSE

server1 = MCPServerSSE(url="http://127.0.0.1:8000/sse")
server2 = MCPServerSSE(url="http://127.0.0.1:8001/sse")

model = OpenAIModel(
    "gpt-4o",
    provider=AzureProvider(
        azure_endpoint=os.environ["LLM_URL"],
        api_version="2025-01-01-preview",
        api_key=os.environ["LLM_API_KEY"],
    ),
)
agent = Agent(model, toolsets=[server1, server2])


async def main():
    async with agent:  # opens MCP connection once
        print("Agent is ready! Type 'quit' to exit.\n")
        while True:
            user_msg = input("You: ")
            if user_msg.strip().lower() in {"quit", "exit"}:
                print("EXIT!")
                break

            try:
                result = await agent.run(user_msg)
                print("Agent:", result.output)
            except Exception as e:
                print("Agent error:", e)


if __name__ == "__main__":
    asyncio.run(main())
