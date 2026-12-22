import asyncio
import time

async def sleep(n : float) -> float:
    time.sleep(n)
    return n



async def ticker() -> None:
    for _ in range(4):
        print("tick")
        await asyncio.sleep(1)


async def main() -> None:
    start = time.perf_counter()
    for _ in range(4):
        await sleep(1)
    print(f"seq took {time.perf_counter() - start:.3f}s")

    
    start = time.perf_counter()
    res = await asyncio.gather(sleep(1), sleep(1), sleep(1), sleep(1))
    print(f"gather took {time.perf_counter() - start:.3f}s")

    asyncio.create_task(ticker())
    for _ in range(4):
        print("main ждёт sleep")
        await sleep(1)


asyncio.run(main())

