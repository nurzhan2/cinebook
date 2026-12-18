class Countdown:
    def __init__(self, n: int) -> None:
        self.n = n
        self.initial = n

    def __iter__(self):
        val = self.n
        while val > 0:
            yield val
            val -= 1


def countdown_gen(n: int):
    while n > 0:
        yield n
        n -= 1


c = Countdown(2)
for a in c:
    if a == 1:
        break
    print(a)

print(list(c))
