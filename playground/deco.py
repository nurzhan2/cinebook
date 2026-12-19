import time
import functools


def make_counter():

    count = 0

    def inc():
        nonlocal count
        count += 1
        return count

    return inc


a = make_counter()
b = make_counter()
print(a(), a(), a())  # 1 2 3
print(b(), a())  # 1 4


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        print(f"{func.__name__} took {end - start:.3f}")
        return result

    return wrapper


@timer
def slow(n: float) -> str:
    time.sleep(n)
    return "done"


slow(0.5)
print(slow(0.5))

print(slow.__name__)
slow.__wrapped__(0.5)
