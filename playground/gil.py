import time 
import functools

from concurrent.futures import ProcessPoolExecutor , ThreadPoolExecutor



def spot(func):
    @functools.wraps(func)
    def wrapper(*args , **kwargs):
        start = time.perf_counter()
        result = func(*args , **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.3f}s")
        return result
    return wrapper


@spot
def proccess(n: int , func) -> list[int]:

    with ProcessPoolExecutor(4) as ex:
        res = list(ex.map(func , [n]*4))
    return res

@spot
def threds(n: int , func) -> list[int]:
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(func , [n]*4))
    return res

@spot
def cpu(n : int ) -> int:
    return sum(i*i for i in range(n))

@spot
def io(n: int) -> int:
    time.sleep(n)
    return n



if __name__ == "__main__":
    N = 10_000_000


    p_cpu = proccess(N , cpu)
    p_io = proccess(1 , io)
    t_cpu = threds(N , cpu)
    t_io = threds(1 , io)
    c = cpu(N)
    i = io(1)




