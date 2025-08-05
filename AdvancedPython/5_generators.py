'''
1. Generators are one of Python’s most powerful features — useful for writing memory-efficient, 
lazy-evaluated, and composable code.

2. A generator is a special kind of iterator that yields values one at a time using the 
'yield' keyword instead of returning all values at once.
- It remembers state between calls.
- It is lazy: does not compute values until needed.
- Great for handling large datasets or streams.

3. yield vs return
- yield produces a generator | return ends the function
- can be called repeatedly (next()) | one-time value
- remembers internal state | doesn't remember

4. Read world usecases:
- Large File Processing: don't load the whole file in memory
- Infinite Streams (Like Fibonacci, prime numbers etc)
- Controlling Memory Usage: if you need to process millions of items, helps about MemoryError
'''

def part1():
    x = [i**2 for i in range(10000000000)] # memory error

    for el in x:
        print(el)
# part1()

def part2():
    # idea behind the generator
    class Gen:
        def __init__(self, n):
            self.n = n
            self.last = 0
        
        def __next__(self):
            return self.next()
        
        def next(self):
            if self.last == self.n:
                raise StopIteration()
            
            rv = self.last ** 2
            self.last += 1
            return rv
        
    g = Gen(100)
    while True:
        try:
            print(next(g)) # calls __next__
        except StopIteration:
            break
# part2()

def part3():
    # using pythons generator pattern
    # here the space is not being taken for all numbers like in part1()
    def gen(n):
        for i in range(n):
            yield i**2 # just pausus the execution, not stops (not getting rid of the memory (i in this case))
    g = gen(100)
    for i in g:
        print(i)
    
part3()