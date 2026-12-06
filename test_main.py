import asyncio
from main import download_file
import aiohttp

def test_invalid_input():
    async def run():
        async with aiohttp.ClientSession() as s:
            result = await download_file(s, "", "")
            assert result == False
    asyncio.run(run())
    print("Test Passed: Invalid input handled")