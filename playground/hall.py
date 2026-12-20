from collections.abc import Iterator


class Hall:
    def __init__(self, name: str, seats: list[str]):
        self.name = name
        self.seats = seats

    def __repr__(self) -> str:
        return f"Hall({self.name!r}, {len(self)} seats)"

    def __len__(self) -> int:
        return len(self.seats)

    def __getitem__(self, key) -> str:
        return self.seats[key]

    def __contains__(self, item) -> bool:
        return item in self.seats

    def __iter__(self) -> Iterator[str]:
        for i in self.seats:
            yield i

    def __eq__(self, other) -> bool:

        if not isinstance(other, Hall):
            return NotImplemented
        return self.name == other.name

    def __hash__(self) -> int:
        return hash(self.name)


if __name__ == "__main__":
    hall = Hall("Зал 1", ["A1", "A2", "A3", "B1", "B2"])
    print(hall)
    print(len(hall), hall[0], "B2" in hall, "Z9" in hall)
    print(list(hall))
    print(hall == Hall("Зал 1", ["A1"]), hall == "Зал 1")
    print({hall, Hall("Зал 1", [])})
