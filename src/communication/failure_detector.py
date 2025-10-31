import asyncio

class SimpleFailureDetector:
    def __init__(self, peers, interval=1.0):
        self.peers = peers
        self.interval = interval
        self.failed = set()

    async def run(self, check_fn):
        while True:
            for p in self.peers:
                ok = await check_fn(p)
                if not ok:
                    self.failed.add(p)
                else:
                    self.failed.discard(p)
            await asyncio.sleep(self.interval)
