from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Numeric,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Hall(Base):
    __tablename__ = "halls"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)


class Movie(Base):
    __tablename__ = "movies"
    __table_args__ = (
        CheckConstraint("duration_min > 0", name="movie_duration_check"),
        CheckConstraint("rating between 0 and 10", name="movie_rating_check"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    duration_min: Mapped[int]
    rating: Mapped[Decimal] = mapped_column(Numeric(3, 1))


class Seat(Base):
    __tablename__ = "seats"
    __table_args__ = (UniqueConstraint("hall_id", "row", "num"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    hall_id: Mapped[int] = mapped_column(ForeignKey("halls.id"))
    row: Mapped[str]
    num: Mapped[int]


class Screening(Base):
    __tablename__ = "sessions"
    __table_args__ = (CheckConstraint("price > 0", name="session_price_check"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    movie_id: Mapped[int] = mapped_column(ForeignKey("movies.id"))
    hall_id: Mapped[int] = mapped_column(ForeignKey("halls.id"))
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    price: Mapped[int]


class Booking(Base):
    __tablename__ = "bookings"
    __table_args__ = (
        CheckConstraint("user_email like '%@%'"),
        CheckConstraint("status in ('held' , 'paid' , 'cancelled')"),
        Index(
            "one_active_booking",
            "session_id",
            "seat_id",
            unique=True,
            postgresql_where=text("status <> 'cancelled'"),
        ),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id"))
    seat_id: Mapped[int] = mapped_column(ForeignKey("seats.id"))
    user_email: Mapped[str]
    status: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    def __repr__(self):
        print(
            f"id = {self.id}, session id = {self.session_id} , seat id = {self.seat_id} , user email = {self.user_email} , status = {self.status} , created at = {self.created_at}"
        )
