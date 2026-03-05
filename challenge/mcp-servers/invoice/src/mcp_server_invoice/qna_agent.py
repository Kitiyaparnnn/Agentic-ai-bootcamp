from pydantic_ai import Agent
from openai import AsyncOpenAI
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.mcp import MCPServerStdio
import os

from pydantic import BaseModel

class AgentOutput(BaseModel):
    output: str

system_prompt = """
You are an online music store agent tasked to retrieve a list of song tracks.
Only base your reply on the context provided.
"""

class QNAAgent:
    def __init__(self,nvidia_api_key,mcp_server_qna_path,inf_url):
        ## TODO
        ## define MCP server, model and agent
        print(f"→ Connecting to server: {mcp_server_qna_path}")
        self.mcp_server = MCPServerStdio(
            command="uv",
            args=[
                "--directory",
                mcp_server_qna_path,
                "run",
                "mcp-server-qna",
                "--db-path",
                "data/chinook.db",
            ],
        )

        openai_client = AsyncOpenAI(api_key=nvidia_api_key, base_url=inf_url)
        model = OpenAIModel(
            "meta/llama-3.2-3b-instruct",
            provider=OpenAIProvider(openai_client=openai_client),
        )

        self.agent = Agent(
            model=model,
            system_prompt=system_prompt,
            mcp_servers=[self.mcp_server],
            result_type=AgentOutput,
        )

    async def run(self,query):
        ## TODO
        ## run agent with mcp servers and return output
        async with self.agent.run_mcp_servers():
            result = await self.agent.run(query)
        return result.data.output