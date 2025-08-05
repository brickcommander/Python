'''
Lambda Function
- A simple 1-line function
- Do not use def or return keywords. (These are implicit)
'''
# Normal function
def double(x):
    return x*2
  
# 1 
double = lambda x: x*2
print(double(2))

# 2
add = lambda x,y: x+y
print(add(5, 7))

# 3
maxValue = lambda x,y: x if x > y else y
print(maxValue(3, 1))

'''
map
- Apply same function to each element of a sequence
- Return the modified list

1. List: [m, n, p]
2. Function: f()
3. after applying map
4. List: [f(m), f(n), f(p)]
'''
currList = [4, 3, 2, 1]
newList = list(map(lambda x: x**2, currList))
print("map", newList)


'''
filter
- Filter items out of a sequence
- Reutrns filtered list

1. List: [m, n, p]
2. Condition: c()
3. after applying filter
4. List: [m, n]
'''
currList = [4, 3, 2, 1]
newList = list(filter(lambda x:x>2, currList))
print("filter", newList)

newList = list(map(lambda x: x**2, filter(lambda x:x>2, currList)))
print("filter -> map", newList)


'''
reduce
- Applies same operation to items of a sequence
- User result of operation as first param of next operation
- returns an item, not a list

1. List: [m, n, p]
2. Function: f()
3. apply reduce
4. f(f(m, n), p)
'''
currList = [4, 3, 2, 1]
# reduce currList to give the multiple of all items in currList
from functools import reduce
multipliedValue = reduce(lambda x,y: x*y, currList)
print("reduce", multipliedValue)