from typing import Protocol

from cinebook.models import Booking, Seat


class PaymentProvider(Protocol):
    def pay(self, amount: int) -> bool: ...


class FakePay:
    def pay(self, amount: int) -> bool:
        return True


class LimitPay:
    def __init__(self, limit: int):
        self.limit = limit

    def pay(self, amount: int) -> bool:
        return self.limit >= amount


def checkout(b: Booking, price: int, provider: PaymentProvider) -> bool:
    amount = b.total(price)
    return provider.pay(amount)


if __name__ == "__main__":
    b1 = Booking("Нуржан", [Seat("A", 1), Seat("A", 2)])
    print(checkout(b1, 3000, FakePay()))
    print(checkout(b1, 3000, LimitPay(6000)))
    print(checkout(b1, 3000, LimitPay(2000)))
