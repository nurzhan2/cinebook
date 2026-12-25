import asyncio

from cinebook.booking import book_seat
from cinebook.db import Session, engine


async def main():
    async with Session() as s:
        b = await book_seat(s, 5, 2, "nurzhankalmurat@gmail.com")
        print(b)
    await engine.dispose()


asyncio.run(main())
