import asyncio
import aiohttp


async def fetch_url(session, url):
    async with session.get(url) as response:
        data = await response.text()
        print(f"Downloaded {len(data)} characters from {url}")


async def main():
    async with aiohttp.ClientSession() as session:
        urls = [
            "https://example.com",
            "https://httpbin.org/get",
            "https://jsonplaceholder.typicode.com/todos/1"
        ]
        tasks = [fetch_url(session, url) for url in urls]
        await asyncio.gather(*tasks)  # Fetch all URLs concurrently

asyncio.run(main())
