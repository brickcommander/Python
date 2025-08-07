Here’s a **Python OOP Cheatsheet** — from basics to advanced concepts like **MRO** and **C3 linearization** — so you can glance and recall without wading through paragraphs.

---

## **🐍 Python OOP Cheatsheet**

### **1. Class & Object Basics**

```python
class MyClass:
    class_var = "shared"

    def __init__(self, x):
        self.instance_var = x

obj = MyClass(10)
```

* **Class variables** → Shared by all instances.
* **Instance variables** → Unique to each instance.

---

### **2. Static, Class & Instance Methods**

```python
class Demo:
    @staticmethod
    def util(): pass   # No self/cls

    @classmethod
    def factory(cls):  # Gets class, not instance
        return cls()

    def normal(self): pass  # Needs self
```

---

### **3. Inheritance**

```python
class A: pass
class B(A): pass  # Single
class C(A, B): pass  # Multiple
```

* **Types**: Single, Multiple, Multilevel, Hierarchical, Hybrid.
* **Overriding**: Child redefines a parent method.
* Use `super()` to call parent method.

---

### **4. MRO & C3 Linearization**

* **MRO** = Method Resolution Order (lookup order for methods/attributes in inheritance tree).

```python
class A: pass
class B(A): pass
class C(B): pass

print(C.__mro__)  # tuple of resolution order
```

* **C3 Algorithm** ensures consistent order for multiple inheritance:

  1. Parent classes are visited left → right.
  2. Each parent is visited once.
  3. Respect the inheritance graph.

---

### **5. Encapsulation**

* **Convention** only — no strict private members.

```python
self._protected   # hint: internal use
self.__private    # name-mangled
```

---

### **6. Abstraction**

* Use **ABC (Abstract Base Class)** to enforce method definitions.

```python
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): pass
```

---

### **7. Polymorphism**

* Same interface, different behavior.

```python
for obj in [Dog(), Cat()]:
    obj.speak()
```

---

### **8. Special Methods (Magic/Dunder)**

```python
__init__, __str__, __repr__, __len__, __getitem__, __call__, __iter__
```

---

### **9. Closures & Decorators**

```python
def outer():
    x = 10
    def inner(): return x
    return inner

from functools import lru_cache
@lru_cache(maxsize=128)
def fib(n): ...
```

---

### **10. Useful Decorators**

* `@classmethod` – Works with class, not instance.
* `@staticmethod` – Utility, no class/instance context.
* `@property` – Getter without calling as a function.
* `@abstractmethod` – Must be overridden in subclass.
* `@lru_cache` – Memoization for function results.
* `@overload` (from `typing`) – Type hint overloading.

---

### **11. Scope & LEGB Rule**

* **Local** → **Enclosing** → **Global** → **Built-in**.
* `global` → assign to global variable.
* `nonlocal` → assign to enclosing scope variable.

---

### **12. Data Classes**

```python
from dataclasses import dataclass
@dataclass
class Point:
    x: int
    y: int
```

---

### **13. Slots (Memory Optimization)**

```python
class Person:
    __slots__ = ("name", "age")
```

Prevents dynamic creation of attributes.

---

### **14. Copying Objects**

```python
import copy
copy.copy(obj)      # shallow
copy.deepcopy(obj)  # deep
```

---

### **15. Advanced: Metaclasses**

* Class **factories** — `type` is the default metaclass.

```python
class Meta(type): ...
class MyClass(metaclass=Meta): ...
```

---

This way, it’s short enough to revise quickly but still covers advanced OOP details like **MRO** and **C3**.

---

If you want, I can also make a **graphical OOP mind map** showing MRO, decorators, inheritance types, and scopes visually so you recall them faster. That would make the cheat sheet *stick* in your head like a Netflix opening theme.
