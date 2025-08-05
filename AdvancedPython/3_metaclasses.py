'''
* In python classes are actually objects thats why we can return Hi(class) like a variable.
* How class is an object? If class is an object then that means that there is some higher
level class which is creating these object for us? Yes. (type) -> higher level class
'''
def part1():
    def hello():
        class Hi:
            pass

        return Hi
    x = hello()
    x()
# part1()

def part2():
    class Test:
        pass
    print(Test)
    print(type(Test)) # -> 'type'
# part2()

def part3():
    # creating object of class 'type' (higher level class)
    
    # statement 1
    class Test:
        pass
    print(Test())
    print(Test)

    # statement 2
    Test = type('Test', (), {}) 
    # type() is used to create new types (classes) dynamically, or to get the type of an existing object
    # first argument -> name of the new class
    # second argument -> tuple of base classes that the new class will inherit from
    # third argument -> dictionary containing the attributes and methods of the class

    print(Test())
    print(Test)
    # statement 1 and statement 2 are equivalent

# part3()

def part4():
    class Foo:
        def show(self):
            print("hi")

    def add_attribute(self):
        self.z = 9

    Test = type('Test', (Foo,), {"x": 5, "add_attribute": add_attribute})
    t = Test()
    t.wy = "hello"
    print(t.wy, t.x)
    t.show()
    t.add_attribute() # added the attribute z in the context of t
    print(t.z) # will work now
# part4()

def part5():
    # creating meta classes
    # need to pass type to create meta class
    class Meta(type):
        def __new__(self, class_name, bases, attributes): # called first, used to modify the construction of the object
            print(attributes)
            updated_attributes = {}
            for name, value in attributes.items():
                if name.startswith("__"):
                    updated_attributes[name] = value
                else:
                    updated_attributes[name.upper()] = value
            print(updated_attributes) # uppercases all the attributes
            return type(class_name, bases, updated_attributes)
        
    class Dog(metaclass=Meta):
        x=5
        y=8
        def hello(self):
            print("hi")
    
    d = Dog()
    # print(d.x) # won't work
    print(d.X) # will work
part5()

