from cinebook.models import Seat


def first[T](item: list[T]) -> T | None:
    return item[0] if item else None


if __name__ == "__main__":
    print(first([1, 2, 3]))
    print(first([Seat("A", 2), Seat("B", 3)]))
    print(first([]))

    s = first([Seat("A", 1)])
    reveal_type(s)
    n = first([1, 2, 3])
    reveal_type(n)
