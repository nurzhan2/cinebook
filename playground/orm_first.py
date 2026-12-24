import asyncio

from sqlalchemy import select

from cinebook.db import Session, engine
from cinebook.models import Movie


async def main() -> None:

    async with Session() as s:
        stmt = select(Movie).where(Movie.rating >= 8).order_by(Movie.rating.desc())
        movies = await s.scalars(select(Movie))
        for m in movies:
            print(f"{m.title} : {m.rating}")

        movies2 = await s.scalars(stmt)
        for item in movies2:
            print(f"{item.title} : {item.rating}")
        print(stmt)

    await engine.dispose()


asyncio.run(main())
