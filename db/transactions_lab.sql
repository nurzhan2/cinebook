-- Транзакции: лабы на двух окнах psql (A — левое, B — правое).
-- Не запускать файл целиком: команды выполняются по очереди в указанном окне.
-- psql: docker exec -it cinebook-pg psql -U postgres -d cinebook
-- Приглашения: =# обычный режим, =*# внутри транзакции, =!# транзакция сломана (только ROLLBACK), -# запрос не закончен (нет ;)

-- Подготовка: лабораторный кошелёк (не часть схемы CineBook)
DROP TABLE IF EXISTS wallets;
CREATE TABLE wallets (email TEXT PRIMARY KEY, balance INT NOT NULL);
INSERT INTO wallets VALUES ('a@test.kz', 1000), ('b@test.kz', 1000);


-- Лаба 1. ROLLBACK (одно окно)
BEGIN;
INSERT INTO bookings (session_id, seat_id, user_email, status)
VALUES (1, 7, 'a@test.kz', 'held') RETURNING id;
SELECT id, status FROM bookings WHERE session_id = 1 AND seat_id = 7;  -- своя транзакция видит свою вставку
ROLLBACK;
SELECT id, status FROM bookings WHERE session_id = 1 AND seat_id = 7;  -- 0 rows
-- id из RETURNING назад не возвращается: последовательность не откатывается


-- Лаба 2. Видимость (Read Committed)
-- A: BEGIN;
-- A: INSERT INTO bookings (session_id, seat_id, user_email, status) VALUES (1, 7, 'a@test.kz', 'held');
-- B: SELECT id, status FROM bookings WHERE session_id = 1 AND seat_id = 7;   -- 0 rows: чужой черновик не виден (dirty read запрещён)
-- A: COMMIT;
-- B: тот же SELECT                                                           -- теперь видно


-- Лаба 3. Гонка за одно место
-- A: BEGIN;
-- A: INSERT ... VALUES (1, 7, 'a@test.kz', 'held');
-- B: BEGIN;
-- B: INSERT ... VALUES (1, 7, 'b@test.kz', 'held');   -- ВИСИТ: индекс one_active_booking ждёт исхода A
-- A: COMMIT;
-- B: ERROR: duplicate key value violates unique constraint "one_active_booking"  → =!#, COMMIT ответит ROLLBACK
-- Если A сделает ROLLBACK — B вставит бронь успешно.
-- Вывод: двойную продажу запрещает схема (частичный уникальный индекс), на любом уровне изоляции.


-- Лаба 4. Lost update (кошелёк, два билета по 600)
-- UPDATE wallets SET balance = 1000 WHERE email = 'a@test.kz';
-- A: BEGIN;
-- A: SELECT balance FROM wallets WHERE email = 'a@test.kz';          -- 1000, хватает
-- B: BEGIN;
-- B: SELECT balance FROM wallets WHERE email = 'a@test.kz';          -- 1000, хватает
-- A: UPDATE wallets SET balance = 400 WHERE email = 'a@test.kz';     -- число посчитано «в коде»
-- A: COMMIT;
-- B: UPDATE wallets SET balance = 400 WHERE email = 'a@test.kz';     -- ждал блокировку, но решение уже по старому чтению
-- B: COMMIT;
-- Итог: 400 — продано 2 билета, списано за 1 (lost update).

-- Защита 1: SELECT ... FOR UPDATE (блокировка в момент чтения)
-- UPDATE wallets SET balance = 600 WHERE email = 'a@test.kz';
-- A: BEGIN;
-- A: SELECT balance FROM wallets WHERE email = 'a@test.kz' FOR UPDATE;   -- 600
-- B: BEGIN;
-- B: SELECT balance FROM wallets WHERE email = 'a@test.kz' FOR UPDATE;   -- ВИСИТ уже на чтении
-- A: UPDATE wallets SET balance = 0 WHERE email = 'a@test.kz';
-- A: COMMIT;
-- B: видит 0 → отказ → ROLLBACK;

-- Защита 2: атомарный UPDATE (проверка и списание одним запросом)
-- UPDATE wallets SET balance = 600 WHERE email = 'a@test.kz';
-- A: BEGIN;
-- A: UPDATE wallets SET balance = balance - 600 WHERE email = 'a@test.kz' AND balance >= 600;   -- UPDATE 1
-- B: BEGIN;
-- B: тот же UPDATE                                                                             -- ВИСИТ
-- A: COMMIT;
-- B: UPDATE 0 — после ожидания строка перечитана, WHERE проверен заново по свежему балансу


-- Лаба 5. Deadlock (блокировки в обратном порядке)
-- A: BEGIN;
-- A: UPDATE wallets SET balance = balance - 100 WHERE email = 'a@test.kz';
-- B: BEGIN;
-- B: UPDATE wallets SET balance = balance - 100 WHERE email = 'b@test.kz';
-- A: UPDATE wallets SET balance = balance + 100 WHERE email = 'b@test.kz';   -- A ждёт B
-- B: UPDATE wallets SET balance = balance + 100 WHERE email = 'a@test.kz';   -- B ждёт A
-- Через ~1 с (deadlock_timeout): ERROR: deadlock detected (40P01) у одной, вторая продолжает.
-- Защита: брать строки в одном порядке (например, по id), retry на 40P01, короткие транзакции.


-- Лаба 6. Read Committed vs Repeatable Read
-- A: BEGIN;
-- A: SELECT balance FROM wallets WHERE email = 'b@test.kz';
-- B: UPDATE wallets SET balance = 777 WHERE email = 'b@test.kz';
-- A: SELECT balance FROM wallets WHERE email = 'b@test.kz';          -- 777: каждый запрос — свежий снимок (non-repeatable read)
-- A: COMMIT;

-- A: BEGIN ISOLATION LEVEL REPEATABLE READ;
-- A: SELECT balance FROM wallets WHERE email = 'b@test.kz';          -- 777, снимок на всю транзакцию
-- B: UPDATE wallets SET balance = 555 WHERE email = 'b@test.kz';
-- A: SELECT balance FROM wallets WHERE email = 'b@test.kz';          -- всё ещё 777
-- A: UPDATE wallets SET balance = balance - 100 WHERE email = 'b@test.kz';
--    ERROR: could not serialize access due to concurrent update (40001) → ROLLBACK, retry всей транзакции


-- Лаба 7. Write skew: правило «у пользователя ≤ 1 активной брони на сеанс» (в схеме его нет, только в коде)
-- A: BEGIN ISOLATION LEVEL REPEATABLE READ;
-- A: SELECT count(*) FROM bookings WHERE session_id = 1 AND user_email = 'c@test.kz' AND status <> 'cancelled';   -- 0
-- B: BEGIN ISOLATION LEVEL REPEATABLE READ;
-- B: тот же SELECT                                                                                               -- 0
-- A: INSERT INTO bookings (session_id, seat_id, user_email, status) VALUES (1, 8, 'c@test.kz', 'held');
-- B: INSERT INTO bookings (session_id, seat_id, user_email, status) VALUES (1, 10, 'c@test.kz', 'held');
-- A: COMMIT;  B: COMMIT;   -- обе прошли: 2 брони, правило нарушено (разные строки — конфликта по строкам нет)

-- DELETE FROM bookings WHERE user_email = 'c@test.kz';
-- То же с BEGIN ISOLATION LEVEL SERIALIZABLE в обоих окнах:
-- B: COMMIT → ERROR: could not serialize access due to read/write dependencies among transactions (40001)
-- Serializable учитывает прочитанное; защищает только среди Serializable-транзакций.


-- Уборка после лаб
-- DELETE FROM bookings WHERE user_email IN ('a@test.kz', 'b@test.kz', 'c@test.kz');
-- DROP TABLE wallets;
