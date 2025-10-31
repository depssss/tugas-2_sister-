import aiohttp

async def send_json(url: str, payload: dict, timeout=3):
    async with aiohttp.ClientSession() as session:
        try:
            async with session.post(url, json=payload, timeout=timeout) as resp:
                return await resp.json()
        except Exception as e:
            return {'error': str(e)}
