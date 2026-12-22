DROP TABLE IF EXISTS bookings, sessions, seats, movies, halls CASCADE;

CREATE TABLE IF NOT EXISTS halls(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL UNIQUE 
);

CREATE TABLE IF NOT EXISTS movies(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title TEXT NOT NULL, 
    duration_min INT NOT NULL CHECK( duration_min > 0),
    rating NUMERIC(3, 1) NOT NULL CHECK( rating BETWEEN 0 AND 10)
);

CREATE TABLE IF NOT EXISTS seats(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    hall_id INT NOT NULL REFERENCES halls(id),
    row TEXT NOT NULL, 
    num INT NOT NULL, 
    UNIQUE(hall_id , row , num)

);

CREATE TABLE IF NOT EXISTS sessions(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    movie_id INT NOT NULL REFERENCES movies(id),
    hall_id INT NOT NULL REFERENCES halls(id),
    starts_at TIMESTAMPTZ NOT NULL, 
    price INT NOT NULL CHECK(price > 0)
);

CREATE TABLE IF NOT EXISTS bookings(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    session_id INT NOT NULL REFERENCES sessions(id),
    seat_id INT NOT NULL REFERENCES seats(id),
    user_email TEXT NOT NULL CHECK(user_email LIKE '%@%'),
    status TEXT NOT NULL CHECK( status in ('held' , 'paid' , 'cancelled')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE UNIQUE INDEX one_active_booking
    ON bookings(session_id , seat_id)
    WHERE status <> 'cancelled';