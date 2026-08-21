import asyncio
import time


async def async_task():
    await asyncio.sleep(3)
    print("async")


async def main():
    task = asyncio.create_task(async_task())

    print("sync code")

    await task


asyncio.run(main())