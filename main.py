import asyncio
import aiohttp
import os

async def download_file(session, url, filename):
    # Input check
    if not url or not filename:
        print(f"Invalid input for {filename}")
        return False
    try:
        async with session.get(url) as response:
            if response.status != 200:
                print(f"Failed: {url} - Status {response.status}")
                return False
            content = await response.read()
            with open(filename, 'wb') as f:
                f.write(content)
            print(f"Downloaded: {filename} - {len(content)} bytes")
            return True
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return False

async def main():
    urls = [
        ("https://jsonplaceholder.typicode.com/posts/1", "post1.json"),
        ("https://jsonplaceholder.typicode.com/posts/2", "post2.json"),
        ("https://jsonplaceholder.typicode.com/users/1", "user1.json"),
    ]
    os.makedirs("downloads", exist_ok=True)
    async with aiohttp.ClientSession() as session:
        tasks = [download_file(session, url, f"downloads/{name}") for url, name in urls]
        results = await asyncio.gather(*tasks)
        print(f"Done: {sum(results)}/{len(results)} downloaded")

if __name__ == "__main__":
    asyncio.run(main()) 