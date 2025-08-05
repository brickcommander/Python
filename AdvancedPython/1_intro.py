def part1():
    def make_class(x):
        class Dog:
            def __init__(self, name):
                self.name = name
            
            def print_value(self):
                print("x="+str(x))

        return Dog # returning class

    cls = make_class(10)
    d = cls("Tim") # creating object of Dog
    print(d.name)
    d.print_value()

# part1()

# ----------------------------------------------------------
def part2():
    for i in range(10):
        def show(): # getting overridden by itself everytime the loop runs
            print(i*2) # 2 -- 18
        show()

# part2()

# ----------------------------------------------------------
def part3():
    for i in range(10):
        def show(): # getting overridded by itself everytime the loop runs
            print(i*2) # only 18 is printed.
    i+=1
    show() # -> 20
    print(i) # -> 10
    # Python closures capture variables by reference, not by value
    # thats why, if we change i, show() value will also change

# part3()

# ----------------------------------------------------------

# In python everything is an object
# part4, func(), rv(), x, any class are all objects
def part4():
    import inspect
    def func(x):
        if x == 1:
            def rv():
                print("X is equal to 1")
        else:
            def rv():
                print("X is not 1")
        return rv # returning function
    
    new_func = func(2)
    new_func()
    print(id(new_func))
    print(inspect.getsource(new_func)) # returns the source code of new_func


