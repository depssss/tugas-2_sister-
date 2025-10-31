import asyncio
from enum import Enum
from collections import defaultdict

class LockType(Enum):
    SHARED = 'S'
    EXCLUSIVE = 'X'

class DistributedLockManager:
    def __init__(self):
        self.locks = defaultdict(list)
        self.lock = asyncio.Lock()

    async def acquire(self, resource: str, owner: str, lock_type: LockType, timeout: float = 5.0):
        async with self.lock:
            holders = self.locks[resource]
            if not holders:
                holders.append((lock_type, owner))
                return True
            if lock_type == LockType.SHARED and all(h[0] == LockType.SHARED for h in holders):
                holders.append((lock_type, owner))
                return True
        deadline = asyncio.get_event_loop().time() + timeout
        while asyncio.get_event_loop().time() < deadline:
            await asyncio.sleep(0.05)
            async with self.lock:
                holders = self.locks[resource]
                if not holders:
                    holders.append((lock_type, owner))
                    return True
                if lock_type == LockType.SHARED and all(h[0] == LockType.SHARED for h in holders):
                    holders.append((lock_type, owner))
                    return True
        return False

    async def release(self, resource: str, owner: str):
        async with self.lock:
            holders = self.locks.get(resource, [])
            new = [h for h in holders if h[1] != owner]
            if new:
                self.locks[resource] = new
            else:
                if resource in self.locks:
                    del self.locks[resource]
            return True
