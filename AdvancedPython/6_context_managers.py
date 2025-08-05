'''
1. A context manager allows you to allocate and release resources automatically using the 'with' statement.
2. Usecase:
- File I/O
- Database Connections / Transactions - Auto commits / rollbacks
- Lock Management in Multithreading
- Timer / Benchmarking Code
3. contextlib -> Decorator for creating simple context managers
'''
'''
def explanation:
    with something:
        # do stuff
        pass
    __enter()__ -> called when the block starts
    __end()__ -> called when the block ends

    Example:
        with open("file.txt", "r") as f:
            contents = f.read()
        - open() returns a context manager.
        - It automatically closes the file at the end, even if an error occurs.
'''

def part1():
    file = open("AdvancedPython/file.txt", "a")
    try:
        file.write("Hi")
    finally:
        file.close()
# part1()

def part2():
    # equivalent to part1()
    with open("AdvancedPython/file.txt", "a") as file:
        file.write("Hello")
# part2()

def part3():
    class File:
        def __init__(self, filename, method):
            self.file = open(filename, method)
        def __enter__(self):
            print("Enter")
            return self.file    
        def __exit__(self, type, value, traceback): # regardless of exception, it will be run
            print("Exit", "\n **", type, "\n **", value, "\n **", traceback)
            self.file.close()
            return True # tells the python that we handled the exception gracefully and don't wannt crash
        
    with File("AdvancedPython/file.txt", "a") as f:
        print("Middle")
        f.write("Hey")
        raise Exception()
# part3()

def part4():
    # using decorator
    from contextlib import contextmanager
    
    @contextmanager
    def file(filename, method):
        print("Enter")
        file = open(filename, method)
        yield file
        file.close()
        print("Exit")

    with file("AdvancedPython/file.txt", "a") as f: # a->append
        print("Middle") 
        f.write("hheeyy2")
        f.write("HHeeYY")
part4()