import time
from contextlib import contextmanager


class Timer:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.end = time.perf_counter()
        self.diff = self.end - self.start
        print(f"{self.name} closed in {self.diff:.3f}")


# with Timer("boom"):
#    raise ValueError("oops")


@contextmanager
def timer(name):
    start = time.perf_counter()
    try:
        yield

    finally:
        end = time.perf_counter()
        print(f"{name} closed in {end - start:.3f}s")


with timer("sleep"):
    time.sleep(0.4)

with timer("boom"):
    raise ValueError("oops")
