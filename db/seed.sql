-- тестовые данные: 3 зала, 5 фильмов, сеансы на 3 дня, случайные брони
TRUNCATE bookings, sessions, seats, movies, halls RESTART IDENTITY CASCADE;
SELECT setseed(0.42);

INSERT INTO halls (name) VALUES ('Зал 1'), ('Зал 2'), ('IMAX');

-- ряды A..H по 10 мест в каждом зале
INSERT INTO seats (hall_id, row, num)
SELECT h.id, chr(64 + r), n
FROM halls h, generate_series(1, 8) r, generate_series(1, 10) n;

INSERT INTO movies (title, duration_min, rating) VALUES
    ('Дюна: Часть третья', 165, 8.4),
    ('Kazakh Business', 105, 6.9),
    ('Интерстеллар', 169, 8.7),
    ('Головоломка 3', 96, 7.6),
    ('Аватар: Огонь и пепел', 192, 7.9);

-- 3 дня × 3 сеанса в каждом зале; вечером и в IMAX дороже
INSERT INTO sessions (movie_id, hall_id, starts_at, price)
SELECT 1 + (h.id + d + t) % 5,
       h.id,
       timestamptz '2026-12-25 00:00+05' + d * interval '1 day' + t * interval '1 hour',
       CASE WHEN h.name = 'IMAX' THEN 3500 ELSE 2500 END + CASE WHEN t >= 18 THEN 500 ELSE 0 END
FROM halls h, generate_series(0, 2) d, unnest(ARRAY[14, 18, 21]) t;

-- около 40% мест на каждом сеансе заняты: в основном paid, часть held и cancelled
INSERT INTO bookings (session_id, seat_id, user_email, status)
SELECT s.id, st.id,
       'user' || (1 + floor(random() * 50))::int || '@mail.kz',
       (ARRAY['paid', 'paid', 'paid', 'held', 'cancelled'])[1 + floor(random() * 5)::int]
FROM sessions s
JOIN seats st ON st.hall_id = s.hall_id
WHERE random() < 0.4;


INSERT INTO movies (title, duration_min, rating)  VALUES('Мстители: судный день' , 200 , 10.0);
INSERT INTO sessions (movie_id, hall_id, starts_at, price) VALUES(6, 2 ,'2026-12-25 00:00+05' , 10000 );