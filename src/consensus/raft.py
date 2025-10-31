import asyncio
import random
from enum import Enum

class Role(Enum):
    FOLLOWER = 'follower'
    CANDIDATE = 'candidate'
    LEADER = 'leader'

class RaftNode:
    def __init__(self, node_id, peers):
        self.node_id = node_id
        self.peers = peers
        self.current_term = 0
        self.voted_for = None
        self.role = Role.FOLLOWER
        self.heartbeat_interval = 0.5
        self.election_timeout = random.uniform(1.0, 2.0)
        self._stopped = False

    async def start(self):
        asyncio.create_task(self._run())

    async def _run(self):
        while not self._stopped:
            if self.role == Role.LEADER:
                await self._send_heartbeat()
                await asyncio.sleep(self.heartbeat_interval)
            else:
                await asyncio.sleep(self.election_timeout)
                await self._start_election()

    async def _send_heartbeat(self):
        pass

    async def _start_election(self):
        self.role = Role.CANDIDATE
        self.current_term += 1
        self.role = Role.LEADER

    async def stop(self):
        self._stopped = True
