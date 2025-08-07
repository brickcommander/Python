#### 1. Scope
    - for, if, while do not create new scope in python
    - So anything defines inside them leaks into the enclosing function scope

#### 2. MemoryAddress
    - print(id(new_func)) -> returns the memory address of new_func object

#### 3. *args and **kwargs
    - *args (arguments) - represents the positional arguments
    - **kwargs (key word arguments) - represents the named arguments
    - *args should always come before **kwargs
    - positional arguments should always come before names arguments in definition and calling of method
    
    ___________________________________________________
    def connect_db(*args, host="localhost", port=3306, **kwargs):
        print(f"Connecting to {host}:{port}") # 7:3306
        print("args:", args) # (4, 7, 10)
        print("Extra configs:", kwargs) # {'timeout': 30, 'retries': 3}

    connect_db(4, 7, 10, timeout=30, retries=3, host=7)
    ___________________________________________________

#### 4. Access Modifiers in Python
| Modifier  | Syntax   | Intended Access           | Enforced?                |
| --------- | -------- | ------------------------- | ------------------------ |
| Public    | `name`   | Everywhere                | No                       |
| Protected | `_name`  | Class + Subclass          | No                       |
| Private   | `__name` | Class only (name-mangled) | Partially (via mangling) |


#### 5. enumerate() and zip()
| Function    | Purpose                         | Returns                      |
| ----------- | ------------------------------- | ---------------------------- |
| `enumerate` | Adds index to items in iterable | `(index, item)`              |
| `zip`       | Combines multiple iterables     | `(item1, item2, ...)` tuples |

#### 6. scope of variables
Python looks for variables in this order L -> E -> G -> B
| Level | Meaning                                                     |
| ----- | ----------------------------------------------------------- |
| **L** | **Local** — inside the current function                     |
| **E** | **Enclosing** — outer functions (if nested)                 |
| **G** | **Global** — module-level scope                             |
| **B** | **Built-in** — Python's built-in names (`len`, `sum`, etc.) |

```
To update global x (use global)
x = 10
def update():
    global x
    x = x + 1

update()
print(x)  # 11
```
```
To modify the enclosing x (use nonlocal)
def outer():
    x = 5
    def inner():
        nonlocal x
        x += 1
        print("inner:", x)
    inner()
    print("outer:", x)

outer()
# inner: 6
# outer: 6
```



_______________________
_______________________
_______________________
# TODO:
Great! For a **detailed Python interview**, especially if it’s backend-focused or technical in nature, you should be confident in both **language fundamentals** and **intermediate-to-advanced concepts**. Here's a structured list of topics to prepare:

---

### 🔹 **1. Core Language Concepts**

* Data types (`int`, `float`, `str`, `list`, `tuple`, `set`, `dict`)
* Immutability (e.g., `tuple` vs `list`)
* List vs Tuple vs Set vs Dict – use cases & performance
* String manipulation and slicing
* `*args` and `**kwargs`

---

### 🔹 **2. Control Flow & Iteration**

* `for` vs `while` loops
* `break`, `continue`, `pass`
* `enumerate()`, `zip()`, `range()`
* List/set/dict comprehensions

---

### 🔹 **3. Functions & Scope**

* Function definition & return values
* Default arguments & mutable default pitfall
* Closures and decorators
* Lambda functions
* Recursion
* Scope: `global`, `nonlocal`, LEGB rule

---

### 🔹 **4. Object-Oriented Programming (OOP)**

* Classes & objects
* `__init__`, `__str__`, `__repr__`, `__eq__`, etc.
* Inheritance & method overriding
* Class variables (object) vs instance variables (static)
* `@classmethod`, `@staticmethod`, `@property`

---

### 🔹 **5. Error Handling**

* Try-Except blocks
* Custom exceptions
* `finally` and `else` blocks in exception handling

---

### 🔹 **6. Data Structures & Algorithms**

* Stack, queue, heap, hashmap – implemented using Python
* `collections`: `deque`, `defaultdict`, `Counter`, `OrderedDict`
* Sorting with `key` and `lambda`
* Time complexity analysis

---

### 🔹 **7. Iterators & Generators**

* `__iter__`, `__next__`
* `yield` and `yield from`
* Generator expressions vs list comprehensions

---

### 🔹 **8. File Handling & Context Managers**

* Reading/writing files
* `with open(...) as f:`
* Creating custom context managers using `__enter__` / `__exit__`

---

### 🔹 **9. Modules & Packages**

* `import`, `from ... import ...`
* `__main__` and script execution
* `sys.path`, `PYTHONPATH`

---

### 🔹 **10. Multithreading & Multiprocessing**

* GIL (Global Interpreter Lock)
* `threading` vs `multiprocessing` modules
* `Queue` for communication
* `asyncio` basics if it's a modern backend role

---

### 🔹 **11. Memory Management**

* Reference counting & garbage collection
* `is` vs `==`
* `id()`, object mutability
* `del`, memory leaks in Python

---

### 🔹 **12. Functional Programming Concepts**

* `map()`, `filter()`, `reduce()`, `zip()`
* `functools.lru_cache`
* Higher-order functions

---

### 🔹 **13. Testing & Debugging**

* `unittest`, `pytest`
* Mocking
* Common debugging techniques (`pdb`, `breakpoint()`)

---

### 🔹 **14. Pythonic Code & Best Practices**

* PEP8
* Idiomatic expressions
* `try/except` vs `if`
* Truthy and falsy values

---

If the job is **backend-specific**, also prepare:

* Working with **APIs** using `requests`, `FastAPI`, or `Flask`
* ORMs like **SQLAlchemy**
* Connecting to **databases** (e.g., `sqlite3`, `psycopg2`)
* Serializing/deserializing (`json`, `pickle`)

---