from datetime import UTC, datetime

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from cinebook.models import Booking, Screening, Seat


async def book_seat(
    s: AsyncSession, screening_id: int, seat_id: int, email: str
) -> Booking | None:
    try:
        async with s.begin():
            screen = await s.get(Screening, screening_id)
            if screen is None:
                print("no such a screen")
                return None

            current_time = datetime.now(UTC)
            if screen.starts_at <= current_time:
                print("this session is no longer activ")
                return None

            seat = await s.get(Seat, seat_id)
            if seat is None or seat.hall_id != screen.hall_id:
                print("no such a seat in this screen")
                return None

            book = Booking(
                session_id=screening_id,
                seat_id=seat_id,
                user_email=email,
                status="held",
            )

            s.add(book)
    except IntegrityError:
        print("Seat is taken")
        return None
    return book


# asyncio.run(book_seat())
