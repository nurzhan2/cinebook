--1

SELECT b.id , m.title , st.row , st.num
from bookings b
JOIN sessions s ON b.session_id = s.id
JOIN movies m ON s.movie_id = m.id
JOIN seats st ON b.seat_id = st.id 
LIMIT 5;

--2 

SELECT b.user_email , s.starts_at , h.name , s.price 
FROM bookings b 
JOIN sessions s ON s.id = b.session_id 
JOIN halls h ON h.id = s.hall_id
WHERE b.status = 'paid'
LIMIT 5;

--3

SELECT b.user_email , m.title  , h.name , s.starts_at , st.row , st.num , s.price
from bookings b
JOIN sessions s ON s.id = b.session_id
JOIN movies m ON m.id = s.movie_id
JOIN halls h ON h.id = s.hall_id
JOIN seats st ON st.id = b.seat_id
WHERE b.status = 'paid'
ORDER BY s.starts_at , st.row , st.num
LIMIT 5;

--4 

SELECT st.row , st.num , b.status 
from seats st 
JOIN sessions s ON s.hall_id = st.hall_id
LEFT JOIN bookings b 
    ON b.seat_id = st.id
    AND b.session_id = s.id
    AND b.status <> 'cancelled'
WHERE s.id = 1
    AND b.id IS NULL
ORDER BY st.row , st.num;

--5

SELECT b.status , COUNT(*) from bookings b GROUP BY status;

SELECT h.name , SUM(s.price) AS Revenue
from bookings b
JOIN sessions s ON s.id = b.session_id
JOIN halls h ON h.id = s.hall_id
WHERE b.status = 'paid'
GROUP BY h.name
HAVING SUM(s.price) > 30000
ORDER BY Revenue DESC;


--6 
SELECT s.id , h.name , s.price , 
    ROUND(AVG(s.price) OVER (PARTItION BY s.hall_id) , 2) AS avg_by_hall 
FROM sessions s 
JOIN halls h ON h.id = s.hall_id 
ORDER bY s.id;

--7 

WITH daily AS(
    SELECT s.starts_at::date AS day , SUM(s.price) AS revenue
    FROM bookings b
    JOIN sessions s ON s.id = b.session_id
    WHERE b.status = 'paid'
    GROUP BY Day
)
SELECT day , revenue ,
    SUM(Revenue) OVER (ORDER BY day) AS running 
FROM daily order by  day;

--8 

WITH sold as (
    SELECT session_id , COUNT(*) as cnt
    from bookings b JOIN sessions s ON b.session_id = s.id
    where b.status = 'paid'
    GROUP BY session_id
)

SELECT * from(
    SELECT s.id , s.hall_id , so.cnt, 
        ROW_NUMBER() OVER (PARTItION BY s.hall_id ORDER BY so.cnt DESC) AS rnk
    FROM sessions s JOIN sold so ON so.session_id = s.id
)t
WHERE rnk <= 2
ORDER BY rnk, hall_id;


--9 

CREATE TABLE big_book AS
SELECT g AS id , 'user' || (g%50000) || '@gmail.com' AS  user_email , (g%27) AS session_id 
FROM generate_series(1, 1000000) g;
ANALYZE big_book;

EXPLAIN ANALYZE SELECT * FROM big_book where user_email = 'user777@gmail.com';

--10 
--CREATE INDEX big_book_INDEX on big_book(user_email);
--EXPLAIN ANALYZE SELECT * FROM big_book where user_email = 'user777@gmail.com';


--11 
DROP INDEX big_book_index;
CREATE INDEX big_book_sess_email_idx ON big_book(session_id , user_email);
EXPLAIN ANALYZE SELECT * FROM big_book where user_email = 'user777@gmail.com' AND session_id = 4;
EXPLAIN ANALYZE SELECT * FROM big_book where user_email = 'user777@gmail.com';
EXPLAIN ANALYZE SELECT * FROM big_book where session_id = 4;

--12 
SELECT m.title , 
    COUNT(b.id) AS paid_bookings
from movies m 
LEFT JOIN sessions s ON s.movie_id = m.id
LEFT JOIN bookings b ON b.session_id = s.id AND b.status = 'paid'
GROUP BY m.id
ORDER BY paid_bookings DESC;


SELECT * from movies;

-- 13 
SELECT b.user_email , 
    COUNT(b.id) as paid_bookings
FROM bookings b
WHERE b.status = 'paid'
GROUP BY b.user_email
HAVING COUNT(b.id) > 12
ORDER BY paid_bookings DESC;


--14 

with cap as(
    SELECT st.hall_id  as hall_id, count(st.id) as capacity 
    from seats st
    GROUP by hall_id
)
SELECT s.id , m.title , s.starts_at , 
    count(b.id) as taken , 
    round(count(b.id)*100.0/cap.capacity  , 1) AS percent
from sessions s
join movies m on m.id = s.movie_id
join cap cap on cap.hall_id = s.hall_id
LEFT join bookings b on b.session_id = s.id and b.status <> 'cancelled'
GROUP BY s.id , cap.capacity , m.title 
ORDER BY percent DESC;