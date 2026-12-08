import asyncio

async def download_file(file: str):
    print(f"Downloading {file}...")
    await asyncio.sleep(3)  # Simulates download time
    print(f"{file} downloaded!")

async def main():
    await asyncio.gather(
        download_file("File1"),
        download_file("File2"),
        download_file("File3")
    )

asyncio.run(main())  # Runs all downloads concurrently
