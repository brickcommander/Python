import multiprocessing
import time

'''
What happens when you call p.start()?

A new process is created.
The new process re-imports your main script (the file you ran).
The new process starts execution from the top of your script.

Where does execution start in the new process?
Execution starts at the top of your script, just like when you first run it.
However, only the code inside the if __name__ == '__main__': block is protected from running in the child process.
The multiprocessing module ensures that the target function you specified (e.g., task) is called in the new process.

Why is the if __name__ == '__main__': guard important?
Without this guard, process-creation code would run again in the child process, causing recursive process spawning.
The guard ensures only the main process runs the process-creation code.
'''

def task(sec):
    print(f"sleeping for {sec}")
    time.sleep(12-sec)
    print(f"Exiting : {sec}")
    return sec

def multiprocessingDemo(x, allP):
    print(len(allP))
    p = multiprocessing.Process(target=task, args=[x])
    p.start()
    allP.append(p)

if __name__ == '__main__':
    allP = []
    for i in range(12):
        multiprocessingDemo(i, allP)

    print(len(allP))
    for p in allP:
        p.join()