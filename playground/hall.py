class Hall:
    def __init__(self, name: str, seats: list[str]):
        self.name = name
        self.seats = seats

    def __repr__(self):
        return f"Hall({self.name!r}, {len(self)} seats)"

    def __len__(self):
        return len(self.seats)

    def __getitem__(self, key):
        return self.seats[key]

    def __contains__(self, item):
        return item in self.seats

    def __iter__(self):
        for i in self.seats:
            yield i

    def __eq__(self, other):

        if not isinstance(other, Hall):
            return NotImplemented
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)


if __name__ == "__main__":
    hall = Hall("Зал 1", ["A1", "A2", "A3", "B1", "B2"])
    print(hall)
    print(len(hall), hall[0], "B2" in hall, "Z9" in hall)
    print(list(hall))
    print(hall == Hall("Зал 1", ["A1"]), hall == "Зал 1")
    print({hall, Hall("Зал 1", [])})
