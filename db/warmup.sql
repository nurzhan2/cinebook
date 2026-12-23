select st.id  , h.name 
from seats st
join halls h on st.hall_id = h.id
join sessions s on s.hall_id = h.id
left join bookings b on b.seat_id = st.id and b.status <> 'cancelled' and b.session_id = s.id
WHERE b.id is Null and s.id =1 
GROUP by h.name , st.id 
limit 3;