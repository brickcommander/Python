'''
### List
- Grow and Shrink as needed
- Sequence type
- Sortable

### Tuple
- Immutable (can't add/change)
- Userful for fixed data
- Faster than Lists
- Sequence type

### Set
- Store non duplicate elements
- Very fast access vs Lists
- Math Set ops (union, intersect)
- Unordered

### Dict
- Key/Value Pairs
- Associative array, like Java HashMap
- Unordered

### String
'''

'''
### Sequences (String, List, Tuple)
- indexing                  # (eg. x[6])
- slicing                   # (eg. x[1:4:2] -> [start, end+1, step])
- adding/concatenating
- multiplying
- checking membership (in/not in)
- iterating (for i in x:)
- len(sequence1)
- min(sequence1)            # alpha or numeric types, can't mix types
- max(sequence1)            # alpha or numeric types, can't mix types
- sum(sequence1[1:3])       # only numeric type, can't mix types
- sorted(list1)             # Returns a new list, don't modify the original list
- sequence1.count(item)
- sequence1.index(item)     # Returns the index of first occurrence of the item

#### iterating
x = [7, 8, 3]
for item in x:
    print(item * 2)
OR
for index, item in enumerate(x):
    print(index, item)

#### unpacking
x = ['pig', 'cow', 'horse']
a, b, c = x [number of variables should match the len(x)]

#### constructors - creating a new list
1. x = list()
2. x = ['a', 25, 'dog', 8.43]
3. x = list(typle1)
List Comprehension:
4. x = [m for m in range(8)]
5. x = [z**2 for z in range(10) if z > 4]

#### delete
x = [5, 3, 8, 6]
1. del(x[1])        # index -> x = [5, 8, 6]
2. del(x)           # delete list x

#### append
x.append(7)

#### extend
x = [5, 3] 
y = [1, 2]
x.extend(y) # similar to +, x=x+y

#### insert
x.insert(index, item)           # item could be a item of a sublist
x = [5, 3, 8, 6]
1. x.insert(1, 7)               # x = [5, 7, 3, 8, 6]
2. x.insert(1, ['a', 'm'])      # x = [5, ['a','m'], 7, 3, 8, 6]

#### pop
- pops last item off the list, and return item
x = [5, 3, 8, 6]
1. x.pop() -> return 6 # x = [5, 3, 8]

#### remove
- removes first instance of an item

#### reverse
- reverse the order of the list
x = [5, 2]
x.reverse() # x = [2, 5]

#### sort
- sort the list in place
x = [5, 3, 8]
x.sort()    # x = [3, 5, 8]
- sorted(x) returns a new sorted list without changing the original list x
- x.sort() pust the items of x in sorted order (sorts in place)
'''

'''
### TUPLES
- Supports all operations for sequences
- Immutable, but member objects may be mutable
- If the contents of a list shouldn't change, use a tuple to prevent items
from accidently being added, changes or deleted
- Tuples are more efficient than lists due to Python's implementation

#### constructors
1. x = ()           # no-tiem tuple
2. x = (1, 2, 3)
3. x = 1, 2, 3.     # paranthesis are optional
4. x = 2,           # single-item tuple [need to put comma after, else it will treat as a int]
5. x = tuple(list)

## Update
1. del(x[1])       # error!
2. x[1] = 8        # error!
3. x = ([1,2], 3)  # 2-item tuple: list and int
4. del(x[0][1])    # Works. x = [[1], 3]
'''

'''
### SET
- strips duplicates
- unordered

#### constructors
1. x = {3, 5, 3, 5}     # {5, 3}
2. x = set()            # empty set
3. x = set(list1)       # new set from list

#### Comprehension
x = {3*z for z in range(10) if z > 5}   # x = {18, 21, 24, 27} (random order)

#### Basic Set Operations
1. x.add(item)
2. x.remove(item)
3. len(x)
4. item in x; item not in x
5. x.pop()      # pops random item from set x
6. x.clear()    # deletes all items from set x

#### Mathematical Set Operations
1. set1 & set2 -> set()         # Intersection (AND)
2. set1 | set2 -> set()         # Union (OR)
3. set1 ^ set2 -> set()         # Symmetric Difference (XOR)
4. set1 - set2 -> set()         # Difference (In set1 but not in set2)
5. set1 <= set2 -> boolean      # Subset (set2 contains set1)
6. set1 >= set2 -> boolean      # Superset (set1 contains set2) 
'''

'''
### Dict
- Random order

#### constructors
1. x = {'pork': 25.3, 'meat': 33.8, 'chicken': 22.7}
2. x = dict([('pork', 25.3), ('meat', 33.8), ('chicken', 22.7)]) # passing comma seperated tuples inside of a list
3. x = dict(pork=25.3, meat=33.8, chicken=22.7) # key=value, comma seperated

#### Basic Dict Operations
1. x['meat'] = 25.2         # Add or Change Item in dict x
2. del x['meat']            # remove item from dict x
3. len(x)                   # get length
4. item in x; item not in x # check membership (only looks in keys, not values)
5. x.clear()                # delete all items
6. del x                    # delete dict x

#### Accessing keys and values in a dict
x.keys()    # returns a list of keys in x
x.values()  # returns a list of values in x
x.items()   # returns a list of key-value tuple pairs in x

item in x.values()  # tests membership in x: returns booleann 

#### iterating
for key in x:                   # iterate keys
    print(key, x[key])

for key, value in x.items():    # iterate key-value pairs
    print(k, v)
'''