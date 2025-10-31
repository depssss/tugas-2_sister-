import asyncio
import logging
from aiohttp import web

logger = logging.getLogger(__name__)

class BaseNode:
    def __init__(self, node_id: str, host: str, port: int, peers: list):
        self.node_id = node_id
        self.host = host
        self.port = port
        self.peers = peers
        self.app = web.Application()

    async def start(self):
        runner = web.AppRunner(self.app)
        await runner.setup()
        site = web.TCPSite(runner, self.host, self.port)
        await site.start()
        logger.info(f"Node {self.node_id} listening on {self.host}:{self.port}")

    async def stop(self):
        await self.app.shutdown()
        await self.app.cleanup()
