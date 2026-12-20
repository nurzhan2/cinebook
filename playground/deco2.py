import time
import functools

from contextlib import contextmanager


def timer(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start1 = time.perf_counter()
        result = func(*args, **kwargs)
        end1 = time.perf_counter()

        print(f"function {func.__name__} took {end1 - start1:.3f}s")
        return result

    return wrapper


@timer
def sleep(n: float):
    time.sleep(n)

    return "done sleep"


@contextmanager
def hello(name: str):
    start = time.perf_counter()
    try:
        yield
    finally:
        end = time.perf_counter()
        print(f"{name} took {end - start:.3f}s")


if __name__ == "__main__":
    print(sleep(n=0.6))

    with hello("block"):
        time.sleep(0.5)
