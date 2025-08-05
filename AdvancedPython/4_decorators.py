# helps in changing the behaviours of the function without changing the code
# adding functionaly to the function without modifying the funcion
# usecase of decorators: 1. lets say we want to validate input 2. logging 3. pre/post processing

def part1():
    def func(x):
        def wrapper():
            print("started")
            print(x)
            print("ended")
        return wrapper
    x = func("hello")
    print(x)
    x()
# part1()

def part2():
    def func(f):
        def wrapper():
            print("started")
            f()
            print("ended")
        return wrapper
    
    def func2():
        print("i am func2")
    
    def func3():
        print("i am func3")

    func2 = func(func2)
    func3 = func(func3)
    print(func2)
    func2()
    print(func3)
    func3()
# part2()

def part3():
    # doing part2 with the help of decorators

    def func(f):
        def wrapper():
            print("started")
            f()
            print("ended")
        return wrapper
    
    @func # wrapped by func()
    def func2():
        print("i am func2")
    
    @func
    def func3():
        print("i am func3")

    func3()
    func2()
# part3()

def part4():
    # pass a parameter in func2 or func3
    def func(f):
        def wrapper(*args, **kwargs):
            print("started")
            f(*args, **kwargs)
            print("ended")
        return wrapper
    
    @func # wrapped by func()
    def func2(x):
        print("i am func2: x=\b", x)
    
    @func
    def func3():
        print("i am func3")

    func3()
    func2(3)
# part4()

def part5():
    # return a value from func2 or func3
    def func(f):
        def wrapper(*args, **kwargs):
            print("started")
            rv = f(*args, **kwargs)
            print("ended")
            return rv
        return wrapper
    
    @func # wrapped by func()
    def func2(x):
        print("i am func2: x=\b", x)
        return x*2
    
    @func
    def func3():
        print("i am func3")

    func3()
    y = func2(3)
    print("y from func2:", y)
# part5()

def usecase_example():
    import time
    def timer(func):
        def wrapper(*args, **kwargs):
            start = time.time()
            rv = func()
            total = time.time() - start
            print("Time taken:", total)
            return rv
        return wrapper
    
    @timer
    def test():
        for _ in range(100000):
            pass

    @timer
    def test2():
        time.sleep(2)

    test()
    test2()
usecase_example()
