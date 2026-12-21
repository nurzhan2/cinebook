from dataclasses import dataclass
from typing import Protocol
@dataclass(frozen=True)
class Time:
    sec : int 
    min : int 
    hour : int


t = Time(34, 56 , 17)

print(t)


class PaymentProvider(Protocol):
    def googlepay(self , amount : int ) -> bool: ...

class GooglePay:
    def __init__(self , limit : int , balance : int):
        self.limit = limit
        self.balance = balance
    def googlepay(self , amount : int) -> bool:
        if amount <= self.limit :
            if self.balance - amount < 0:
                print("failure")
                return False
            
            self.balance -= amount
            print("Success!")
            
            return True
        return False

class ApplePay:
    def __init__(self , limit : int, balance : int):
        self.limit = limit
        self.balance = balance
    def applepay(self , amount : int) -> bool:
        if amount <= self.limit :
            if self.balance - amount < 0:
                print("failure")
                return False
            
            self.balance -= amount
            print("Success!")
            
            return True
        return False



def pay(provider : PaymentProvider , amount : int) -> bool:
    return provider.googlepay(amount)

if __name__ == "__main__":

    g = GooglePay(2000 , 5000)
    a = ApplePay(1000, 3000)
    print(pay(g , 2000))
    print(pay(a , 2000))