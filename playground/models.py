from dataclasses import dataclass , field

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
    print(b1.seats, b2.seats)   # у b2 должен быть пустой список
    print(b1.total(2500))       # 5000