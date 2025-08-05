import threading
import time
import random

'''
** IMP **

Yes, when you call time.sleep() in one thread, the Global Interpreter Lock (GIL) 
is released during the sleep period. This allows other threads to run while the 
current thread is sleeping.

Summary:

While one thread is sleeping, other threads can execute.
This is why threading works well for I/O-bound tasks or when threads spend time 
waiting (e.g., on sleep(), network, or file I/O).

*** ***
Even though Python threads are limited by the GIL for CPU-bound tasks, the illusion of 
parallelism can still occur due to:

1. Thread Context Switching
The Python interpreter periodically switches between threads (even during CPU-bound loops), 
so output from different threads can appear interleaved.
Each thread gets a small "time slice" to run, then the GIL is passed to another thread.
2. Print Buffering and Timing
The print statements from different threads may appear close together, making it look 
like threads are running in parallel.
3. System Scheduling
The operating system schedules threads, so their execution order can vary, adding to 
the illusion.
'''

def task(sec):
    print(f"sleeping for {sec} " + str(time.perf_counter()))
    for _ in range(1000000000):
        pass
    print(f"Exiting : {sec}" + str(time.perf_counter()))

def fun():
    t1 = threading.Thread(target=task, args=[4])
    t2 = threading.Thread(target=task, args=[2])
    t3 = threading.Thread(target=task, args=[1])
    
    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

timeStart = time.perf_counter()
fun()
timeEnd = time.perf_counter()
print(timeEnd - timeStart)