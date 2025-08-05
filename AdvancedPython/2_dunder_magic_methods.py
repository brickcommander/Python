# dunder methods or python data model methods are equivalent of operator overloading of c++

# ----------------------------------------------------------
def part5():
    x = [1, 2, 3]
    y = [4, 5]

    print(x + y)
    print(len(x))
    print(x * 3)

# part5()

# ----------------------------------------------------------
def part6():
    class Person:
        def __init__(self, name):
            self.name = name

        def __repr__(self): # dunder method (or python data model methods). 
                            # Equivalent of toString() in java
            return f"Person({self.name})"

        def __mul__(self, x): # *     Ex: p * 4
            if type(x) is not int:
                raise Exception("Invalid argument, must by int")
            self.name = self.name * x

        def __call__(self, y): # ()   Ex: p(2)
            print("called this function", y)
        
        def __len__(self): # len()    Ex: len(p)
             return len(self.name)
    
    p = Person("tim")

    print(p) # repr

    p * 4 # mul
    print(p)

    p(2) # call

    print(len(p)) # len

# part6()

# ----------------------------------------------------------
def part7():
    from queue import Queue as q
    import inspect

    class Queue(q):
        def __repr__(self):
            return f"Queue({self._qsize()})"
        def __add__(self, item):
            self.put(item)
        def __sub__(self, item):
            self.get()

    qu = Queue()
    print(qu)

    qu + 9
    qu + 7
    print(qu)
    qu - 0
    print(qu)

part7()
