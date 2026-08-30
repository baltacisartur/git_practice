import asyncio
import time


lock = asyncio.Lock()
counter = 0

async def increment():
    global counter
    async with lock:
        while counter < 6:
            await asyncio.sleep(0.1)
            counter += 1
            print(f"counter_update")


async def main():
    result = await asyncio.gather(
       increment(),
       increment(),
       increment(),
       increment(),
       increment() 
    )


if __name__ == "__main__":
    asyncio.run(main())