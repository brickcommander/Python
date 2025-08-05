import time
from concurrent.futures import ThreadPoolExecutor

def task(sec):
    print(f"sleeping for {sec}")
    time.sleep(sec)
    print(f"Exiting : {sec}")
    return sec

def poolingDemo():
    with ThreadPoolExecutor() as executor:
        future = executor.submit(task, 3)
        print(future.result())
        future = executor.submit(task, 2)
        print(future.result())
        future = executor.submit(task, 1)
        print(future.result())

poolingDemo()