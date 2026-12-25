import asyncio

from sqlalchemy.exc import IntegrityError

from cinebook.db import Session, engine
from cinebook.models import Booking


async def main():
    async with Session() as s:
        try:
            b = Booking(
                session_id=1, seat_id=5, user_email="orm@test.kz", status="held"
            )
            s.add(b)
            await s.commit()
            print(b.id, b.created_at)
        except IntegrityError:
            await s.rollback()
            print("место уже занято")
    await engine.dispose()


asyncio.run(main())
