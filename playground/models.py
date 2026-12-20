from dataclasses import dataclass , field
from hall import Hall
@dataclass
class Movie:
    title: str
    duration : int
    rating : float = 0.0


@dataclass(frozen=True)
class Seat:
    row : str 
    num : int 

@dataclass
class Booking:
    user : str 
    seats : list[Seat] = field(default_factory = list)

    def total(self , price : int) -> int:
        return len(self.seats)*price



def find_seat(b : Booking , row: str , num : int ) -> Seat | None:
    for seat in b.seats:
        if seat.row == row and seat.num == num :
            return seat
    return None



if __name__ == "__main__":
    print({Seat("17" , 4) , Seat("17" , 4)})
    print({Seat("17" , 4)})
        
    seat = Seat("17" , 4)
    print(seat.num)
    #seat.num = 5 
    #print(seat.mum)

    b1 = Booking("Нуржан")
    b2 = Booking("Мадияр")
    b1.seats.append(Seat("A", 1))
    b1.seats.append(Seat("A", 2))
    print(b1.seats, b2.seats)   
    print(b1.total(2500))       

    s = find_seat(b1 , "A" , 1)
    if s is not None :
        print(s)
    s = find_seat(b1, "A" , 3)
    print(s)

    print(b1.total(2500))         
    s = find_seat(b1, "C", 7)
    #print(s.row)                    