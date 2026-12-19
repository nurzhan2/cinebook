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
print(a(), a(), a())   # 1 2 3
print(b(), a())        # 1 4


def timer(func):

    def wrapper(*args , **kwargs):
        start = time.perf_counter()
        result = func(*args , **kwargs)
        end = time.perf_counter()
        print(start - end)
        return result
    return wrapper

@timer
def slow(n: int) -> str:
    time.sleep(n)
    return "done"


slow(6)