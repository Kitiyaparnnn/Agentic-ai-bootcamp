from mcp import ClientSession
from contextlib import AsyncExitStack
from mcp.client.streamable_http import streamablehttp_client
import os

class MCPHTTPCLIENT:
    def __init__(self,url):
        ## TODO
        ## initialize any required class variables
        self.exit_stack = AsyncExitStack()
        self.url = url
        self.session: ClientSession = None

    async def connect(self):
        ## TODO
        ## connect to mcp server and initialize client session
        print(f"→ Connecting to HTTP server: {self.url}")
        streamablehttp_transport = await self.exit_stack.enter_async_context(
            streamablehttp_client(self.url)
        )
        self.read, self.write, _ = streamablehttp_transport
        self.session = await self.exit_stack.enter_async_context(
            ClientSession(self.read, self.write)
        )
        await self.session.initialize()

    async def cleanup(self):
        ## TODO
        ## clean up resources
        await self.exit_stack.aclose()