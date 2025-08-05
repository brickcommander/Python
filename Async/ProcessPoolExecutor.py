import concurrent.futures
import random
import time

def task(sec):
    print(f"sleeping for {sec}")
    time.sleep(sec)
    print(f"Exiting : {sec}")
    return sec

def fun():
    with concurrent.futures.ProcessPoolExecutor() as executor:
        l = [i if i < 5 else 5 for i in range(20)]
        result = executor.map(task, l)
        for r in result:
            print(r)

if __name__ == '__main__':
    fun()