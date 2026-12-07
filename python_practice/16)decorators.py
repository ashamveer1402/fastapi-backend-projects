import time 

def timer(func):
    def wrapper(*args,**kwargs):
        start=time.perf_counter()

        result=func(*args, **kwargs)

        elapsed=(time.perf_counter() - start)*1000
        print(f"{func.__name__} took {elapsed:.2f} ms")

        return result
    return wrapper


@timer
def compute_sum(n:int)->int:
    return sum(range(n))



print(compute_sum(100_000))