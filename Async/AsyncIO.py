import asyncio

async def say_hello():
    print("Hello")
    await asyncio.sleep(1)  # Simulate async work
    print("World")

asyncio.run(say_hello())

'''
Neither Multithreading Nor MultiProcessing
'''

def function1():
    time.sleep(3)
    print("fun1")

def function2():
    time.sleep(4)
    print("fun2")

def function3():
    time.sleep(5)
    print("fun3")

