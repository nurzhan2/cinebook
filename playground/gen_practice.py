import random
import tracemalloc

from itertools import islice
from datetime import datetime
from collections.abc import Iterator

LEVELS = ["ERROR", "WARNING", "INFO"]


def make_log(path: str, n: int = 1_000_000) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for _ in range(n):
            level = random.choice(LEVELS)
            now = datetime.now()
            f.write(f"{now} {level} db timeout\n")


def read_errors(path: str) -> Iterator[str]:
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if parts[2] == "ERROR":
                yield line.rstrip("\n")


def read_errors_list(path: str) -> list[str]:
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
        return [line.rstrip() for line in lines if line.split()[2] == "ERROR"]


if __name__ == "__main__":
    tracemalloc.start()
    # make_log("app.log")
    # print(tracemalloc.get_traced_memory()[1]/1024**2)
    # tracemalloc.reset_peak()
    print(list(islice(read_errors("app.log"), 3, 8, 2)))

    # print(sum(1 for _ in read_errors_list("app.log")))
    # print(tracemalloc.get_traced_memory()[1] / 1024**2)
    # tracemalloc.reset_peak()

    # print(sum(1 for _ in read_errors("app.log")))
    # print(tracemalloc.get_traced_memory()[1] / 1024**2)
    # tracemalloc.reset_peak()

    tracemalloc.stop()
