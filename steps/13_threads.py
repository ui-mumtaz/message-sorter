import time
from concurrent.futures import ThreadPoolExecutor


def slow_answer(number):
    time.sleep(1)  # we only pretend that a server needs one second
    return number * 10


start = time.perf_counter()
one = [slow_answer(number) for number in range(5)]
print(one, f"{time.perf_counter() - start:.1f} seconds")

start = time.perf_counter()
with ThreadPoolExecutor(5) as pool:
    two = list(pool.map(slow_answer, range(5)))
print(two, f"{time.perf_counter() - start:.1f} seconds")
