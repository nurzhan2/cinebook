import functools
import random
import time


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


def retry(times):

    def deco(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last = None
            for i in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last = e
                    print(f"attempt {i} failed because of {e}")
            raise last

        return wrapper

    return deco


@retry(3)
def hello() -> str:
    num = random.choice([1, 2, 3])
    if num == 3:
        return "hello"
    raise ValueError("bad luck")


print(hello())
