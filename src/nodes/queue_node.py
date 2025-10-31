import asyncio
import aioredis
import json

class DistributedQueueNode:
    def __init__(self, node_id: str, redis_url: str = "redis://localhost"):
        self.node_id = node_id
        self.redis_url = redis_url
        self.loop = asyncio.get_event_loop()
        self.redis = None

    async def connect(self):
        self.redis = await aioredis.from_url(self.redis_url)

    async def enqueue(self, queue: str, message: dict):
        payload = json.dumps(message)
        await self.redis.rpush(queue, payload)

    async def dequeue(self, queue: str, timeout: int = 1):
        res = await self.redis.blpop(queue, timeout=timeout)
        if res:
            _, payload = res
            return json.loads(payload)
        return None

    async def length(self, queue: str):
        return await self.redis.llen(queue)
