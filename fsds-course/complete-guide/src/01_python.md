# Part 1: Python foundations

The course spends about 16 sessions on core Python (variables → dictionaries), then OOP and NumPy. Every later part of the guide is written in Python, so the goal here is that you can **read any line of code in this guide and say what it does.**


## 1.1 Variables, data types and type casting

::: terms
**Key terms for §1.1**

| Term | Meaning |
|---|---|
| **Program / script** | A text file of instructions (`.py`) that Python runs from top to bottom. |
| **Notebook (Jupyter / Colab)** | A document made of *cells*; each cell runs separately and remembers variables from cells already run. "`pd` is not defined" means the import cell hasn't been run yet. |
| **Variable** | A *name* that refers to a value stored in memory, e.g. `age = 21`. |
| **Type / data type** | The kind of value: `int` (whole number), `float` (decimal), `str` (text), `bool` (True/False), `list`, `dict`, and so on. |
| **Dynamic typing** | You never declare types; Python works them out when the code runs. |
| **Type casting** | Converting a value from one type to another, e.g. `int("25")`. |
| **Mutable / immutable** | Mutable objects can be changed in place (list, dict, set); immutable ones cannot (int, float, str, tuple). |
| **Iterable** | Anything you can loop over: a list, string, range, dict, file. |
:::


```python
a = 10          # int
b = 10.5        # float
c = "Sai"       # str
d = True        # bool
e = 3 + 4j      # complex
print(type(a), type(b), type(c), type(d), type(e))

int("25")       # 25
float("3.5")    # 3.5
int(9.99)       # 9
str(100)        # '100'
bool(0), bool(""), bool([])   # (False, False, False)
list("abc")     # ['a', 'b', 'c']
```

**Line by line**

- `a = 10`: create the name `a` and point it at the integer object 10. `=` means **assignment** ("store into"), not mathematical equality.
- `b = 10.5`: a **float** (floating-point number, i.e. a decimal). Floats are stored in binary, so `0.1 + 0.2` gives `0.30000000000000004`; compare floats with `round()` or `math.isclose()`.
- `c = "Sai"`: a **string**: text inside quotes (single or double, it doesn't matter).
- `d = True`: a **Boolean**, only `True` or `False`. Booleans are a subtype of int, so `True + True == 2`.
- `e = 3 + 4j`: a **complex number** (`j` is $\sqrt{-1}$). Rare in data science.
- `print(type(a), …)`: `type()` returns the type of an object, and `print()` shows it: `<class 'int'> <class 'float'> …`.
- `int("25")`: **type casting** from text to an integer. `int("2.5")` raises a `ValueError` because "2.5" isn't a whole number.
- `int(9.99)` gives **9**: casting to int **truncates** (chops off the decimals); it does *not* round. Use `round(9.99)` to get 10.
- `str(100)` gives `'100'`, so you can join it to other text: `"Score: " + str(100)`.
- `bool(0), bool(""), bool([])`: zero, the empty string and the empty list are **falsy** (they count as False in an `if`). Every other number or non-empty container is **truthy**.
- `list("abc")`: a string is an iterable of characters, so `list()` splits it into `['a', 'b', 'c']`.

**Mutable vs immutable in action.** `s = "abc"; s[0] = "z"` raises `TypeError: 'str' object does not support item assignment`, because strings are immutable. You make a *new* string instead: `s = "z" + s[1:]`. Lists are mutable: `L = ["a", "b"]; L[0] = "z"` changes the list in place.

## 1.2 Operators, conditionals and loops

::: terms
**Key terms for §1.2**

| Term | Meaning |
|---|---|
| **Operator** | A symbol that does an operation: `+ - * / // % **`, comparison `== != < >`, logical `and or not`. |
| **Indentation** | The spaces at the start of a line. In Python they *define* blocks (what is inside an `if`, a loop or a function). Use 4 spaces. |
| **Loop** | Repeats a block: `for` (over items) or `while` (while a condition is True). |
:::


```python
7 / 2, 7 // 2, 7 % 2, 2 ** 10      # (3.5, 3, 1, 1024)

marks = 72
if marks >= 75:
    grade = "Distinction"
elif marks >= 60:
    grade = "First class"
else:
    grade = "Pass"

for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=" ")              # 1 2 4 5

n = 5; fact = 1
while n > 0:
    fact *= n; n -= 1
print(fact)                        # 120
```

**Line by line**

- `7 / 2` is **true division** and always gives a float (3.5). `7 // 2` is **floor division**: divide, then round *down* (3). `7 % 2` is the **modulo** (remainder) (1); `x % 2 == 0` tests whether `x` is even. `2 ** 10` is a **power** ($2^{10} = 1024$).
- `if marks >= 75:`: the condition is checked; if it's True, the indented block runs and the rest of the chain is skipped. The colon `:` starts a block.
- `elif` ("else if") is checked only if every condition above it was False. Order matters: put the strictest test first.
- `else:` runs if nothing above was True. With `marks = 72`, the first test fails, the second passes, so `grade = "First class"`.
- `for i in range(1, 6):`: `range(start, stop)` produces 1, 2, 3, 4, 5. **`stop` is excluded**, which is why it ends at 5. `i` takes each value in turn.
- `continue` skips the rest of *this* iteration and jumps to the next value (so 3 is never printed). `break` would leave the loop completely.
- `print(i, end=" ")`: normally `print` ends with a newline; `end=" "` makes it end with a space, so the output stays on one line.
- `n = 5; fact = 1`: a semicolon puts two statements on one line. `fact` starts at 1 because 1 is the identity for multiplication.
- `while n > 0:` repeats while the condition is True. `fact *= n` is shorthand for `fact = fact * n`, and `n -= 1` is `n = n - 1`. The trace: fact = 5, 20, 60, 120, 120 as n goes 5 → 0. If you forget `n -= 1`, the loop never ends (an infinite loop).

## 1.3 Functions, `*args`, `**kwargs` and lambda

::: terms
**Key terms for §1.3**

| Term | Meaning |
|---|---|
| **Expression / statement** | An expression *produces a value* (`2 + 3`); a statement *does something* (`x = 5`, `if …:`). |
| **Function** | A named, reusable block of code: `def name(parameters): … return value`. |
| **Parameter vs argument** | The *parameter* is the variable in the definition (`def f(x)`); the *argument* is the value you pass in (`f(5)`). |
| **Return value** | What a function sends back to the caller (`None` if there is no `return`). |
| **Scope** | Where a variable exists. Variables created inside a function are *local* to it. |
| **Lambda** | A one-line anonymous function: `lambda x: x**2`. |
:::


```python
def area(length, width=1):
    """Return the area of a rectangle."""
    return length * width

def total(*args):
    return sum(args)

def profile(**kwargs):
    return ", ".join(f"{k}={v}" for k, v in kwargs.items())

square = lambda x: x ** 2
print(area(3, 4), total(1, 2, 3), profile(name="Sai", year=3), square(9))
# 12 6 name=Sai, year=3 81

nums = [5, 2, 9, 1]
list(map(lambda x: x * 10, nums))        # [50, 20, 90, 10]
list(filter(lambda x: x % 2 == 1, nums)) # [5, 9, 1]
sorted([("a", 3), ("b", 1)], key=lambda t: t[1])   # [('b', 1), ('a', 3)]
```

**Line by line**

- `def area(length, width=1):` *defines* (creates) a function called `area` with two **parameters**. `width=1` is a **default argument**: if the caller leaves it out, it is 1.
- `"""Return …"""` is a **docstring**: documentation that `help(area)` displays. It is good practice in every function.
- `return length * width` sends the result back to the caller and ends the function.
- `def total(*args):` The `*` gathers **any number of positional arguments** into a tuple called `args`. `total(1, 2, 3)` gives `args = (1, 2, 3)`, and `sum` returns 6.
- `def profile(**kwargs):` The `**` gathers **any number of keyword arguments** (`name=…`) into a dictionary: `kwargs = {"name": "Sai", "year": 3}`.
- `", ".join(…)` glues strings together with `", "` between them. `f"{k}={v}"` is an **f-string**: anything inside `{}` is evaluated and inserted. `for k, v in kwargs.items()` loops over key–value pairs. The whole thing inside `join(…)` is a **generator expression**, a lazy comprehension.
- `square = lambda x: x ** 2` makes a tiny function with no name and stores it in `square`. It is the same as `def square(x): return x ** 2`. Lambdas can contain only one expression.
- `map(f, nums)` applies `f` to every item. It returns a lazy *map object*, so `list()` turns it into a list.
- `filter(f, nums)` keeps the items where `f` returns True (the odd numbers here).
- `sorted(…, key=lambda t: t[1])` sorts the tuples by their **second** element (`t[1]`). The `key` function tells `sorted` *what to compare*. You'll use this pattern for sorting dictionaries by value and models by score.

## 1.4 Strings, lists, list comprehension, dictionaries

::: terms
**Key terms for §1.4**

| Term | Meaning |
|---|---|
| **Comprehension** | A compact way to build a list or dict from a loop: `[x**2 for x in range(5)]`. |
:::


```python
s = "Data Science"
s.lower(), s.upper(), s.split(), s.replace("Data", "AI"), s[::-1], s[0:4]
f"{s} has {len(s)} characters"

L = [3, 1, 4, 1, 5]
L.append(9); L.extend([2, 6]); L.insert(0, 0); L.remove(1); L.pop()
L.sort(); L                                 # [0, 1, 2, 3, 4, 5, 9]

squares = [x**2 for x in range(10) if x % 2 == 0]   # [0, 4, 16, 36, 64]
matrix  = [[i * j for j in range(3)] for i in range(3)]

d = {"name": "Sai", "modules": 3}
d["year"] = 3
d.get("gpa", "n/a")
for k, v in d.items(): print(k, v)
{w: len(w) for w in ["ml", "dl", "genai"]}
```

**Line by line**

- `s.lower()` / `s.upper()`: string **methods** return a *new* string (the original can't change, because strings are immutable).
- `s.split()` splits on whitespace, giving `['Data', 'Science']`. `s.split(",")` would split on commas, which is useful for parsing CSV-like text.
- `s.replace("Data", "AI")` gives `'AI Science'`.
- `s[::-1]` is **slicing** with the pattern `[start:stop:step]`. A step of −1 walks backwards, which reverses the string.
- `s[0:4]` gives characters 0, 1, 2, 3 (`'Data'`). Indexes start at **0**, and `stop` is excluded. `s[-1]` is the last character.
- `len(s)` gives the number of characters (12, including the space).
- `L.append(9)` adds **one** item at the end. `L.extend([2, 6])` adds **each** item of another list. (`append([2, 6])` would add the list itself as a single item.)
- `L.insert(0, 0)` inserts the value 0 at position 0. `L.remove(1)` deletes the **first occurrence of the value** 1. `L.pop()` removes and returns the **last** item.
- `L.sort()` sorts **in place** and returns `None`. That is why `L = L.sort()` is a classic bug: it sets L to None. `sorted(L)` returns a new sorted list instead.
- `[x**2 for x in range(10) if x % 2 == 0]` is a **list comprehension**. Read it as "x squared, for each x in 0–9, if x is even". It is equivalent to a 4-line loop with `append`.
- `[[i * j for j in range(3)] for i in range(3)]` is a **nested** comprehension that builds a 3×3 multiplication table: a list of lists, i.e. a matrix.
- `d = {"name": "Sai", "modules": 3}`: a **dictionary** maps **keys** to **values**. Lookup by key is very fast, $O(1)$ on average.
- `d["year"] = 3` adds a new key, or overwrites the value if the key already exists.
- `d.get("gpa", "n/a")` returns the value if `"gpa"` exists, otherwise the default `"n/a"`. `d["gpa"]` would raise a `KeyError`.
- `d.items()` gives (key, value) pairs to loop over. There are also `d.keys()` and `d.values()`.
- `{w: len(w) for w in […]}` is a **dict comprehension**: `{'ml': 2, 'dl': 2, 'genai': 5}`.

## 1.5 Error handling

::: terms
**Key terms for §1.5**

| Term | Meaning |
|---|---|
| **Exception** | An error raised while the program runs (`ValueError`, `ZeroDivisionError`); it can be *handled* with `try/except`. |
:::


```python
try:
    x = int(input("Number: "))
    print(10 / x)
except ValueError:
    print("Not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("No error")
finally:
    print("Always runs")
```

**Line by line**

- `try:` runs this block "carefully". If an **exception** (runtime error) happens, Python jumps to the matching `except` instead of crashing.
- `input("Number: ")` shows a prompt and returns what the user types, **always as a string**. That is why it is cast with `int(…)`.
- `except ValueError:` handles input that can't be turned into an int ("abc").
- `except ZeroDivisionError:` handles the case where the user typed 0.
- `else:` runs **only if no exception happened**.
- `finally:` runs **always**, with or without an error. It is used for clean-up such as closing files or database connections.
- Good practice: catch *specific* exceptions. A bare `except:` hides real bugs.

## 1.6 Object-oriented programming (OOP)

::: terms
**Key terms for §1.6**

| Term | Meaning |
|---|---|
| **Object** | Any value in Python (a number, a string, a list, a model). Every object has a **type**. |
| **Method** | A function that belongs to an object, called with a dot: `"abc".upper()`. |
| **Class / instance (object)** | A class is a blueprint (`class Car:`); an instance is one object built from it (`my_car = Car()`). |
| **Attribute** | A variable stored on an object (`self.name`). |
| **`self`** | The first parameter of every method; it refers to *this particular* object. |
| **Constructor (`__init__`)** | The method that runs automatically when an object is created, to set its starting attributes. |
| **Inheritance** | A child class reuses (and can change) the code of a parent class. |
:::


The four pillars are **encapsulation** (bundle data and the methods that use it), **inheritance** (reuse a parent class), **polymorphism** (the same method name behaves differently in different classes) and **abstraction** (users call simple methods; the details stay hidden). scikit-learn is built entirely on OOP: every model is a class with `.fit()` and `.predict()` methods.

```python
class Model:
    def __init__(self, name):
        self.name = name
        self._trained = False

    def fit(self, X, y):
        self._trained = True
        return self

    def describe(self):
        return f"{self.name} (trained={self._trained})"

class LinearModel(Model):
    def describe(self):
        return "Linear: " + super().describe()

m = LinearModel("OLS").fit([[1]], [2])
print(m.describe())                    # Linear: OLS (trained=True)
```

**Line by line**

- `class Model:` defines a **class** (a blueprint) called `Model`. By convention, class names use CapitalisedWords.
- `def __init__(self, name):` is the **constructor**: it runs automatically when you write `Model("…")`. The double underscores mark a special ("dunder") method.
- `self.name = name` stores the argument as an **attribute** on *this* object. `self` is the object being built.
- `self._trained = False`: a leading underscore is a convention meaning "internal; don't touch from outside" (encapsulation).
- `def fit(self, X, y):` is a **method**. Python passes the object in as `self` automatically, so you call `m.fit(X, y)`, not `fit(m, X, y)`.
- `return self` returns the object itself so calls can be **chained**: `LinearModel("OLS").fit(…)`. scikit-learn's `fit` does exactly this.
- `class LinearModel(Model):` **inheritance**: `LinearModel` gets every method of `Model` for free.
- `def describe(self):` in the child class **overrides** the parent's version (polymorphism).
- `super().describe()` calls the **parent's** version, so the child *extends* it rather than rewriting it.
- `m = LinearModel("OLS").fit([[1]], [2])` creates an instance (running `__init__`), then fits it. The chaining works because `fit` returns `self`.

The course also shows **multilevel** inheritance (A → B → C) and **multiple** inheritance (`class C(A, B)`). With multiple parents, Python follows the **MRO** (method resolution order, shown by `C.__mro__`): it searches C, then A, then B, then `object`, and uses the first match.

## 1.7 NumPy

::: terms
**Key terms for §1.7**

| Term | Meaning |
|---|---|
| **Module / package / library** | A module is a `.py` file of reusable code; a package is a folder of modules; a library is a published package (NumPy, pandas). Loaded with `import`. |
| **Array (NumPy `ndarray`)** | A grid of values, all the same type, stored compactly for fast maths. |
| **Vectorisation** | Applying an operation to a whole array at once (in fast C code) instead of looping in Python. |
| **Broadcasting** | NumPy's rule for combining arrays of different shapes by stretching size-1 dimensions. |
| **Axis** | A dimension of an array: `axis=0` runs down the rows (column-wise results), `axis=1` runs across the columns (row-wise results). |
:::


NumPy arrays are fixed-type, contiguous blocks of memory, and their operations are **vectorised** (run in C). That makes them 10–100× faster than Python loops. pandas, scikit-learn, TensorFlow and PyTorch are all built on top of NumPy.

```python
import numpy as np
a = np.array([[1, 2, 3], [4, 5, 6]])
a.ndim, a.shape, a.size, a.dtype        # (2, (2, 3), 6, dtype('int64'))
a.reshape(3, 2); a.T; a.flatten()

np.zeros((2, 2)); np.ones(3); np.arange(0, 10, 2); np.linspace(0, 1, 5)
np.random.seed(42); np.random.randn(3)

a + np.array([10, 20, 30])
a * 2

x = np.array([15, 10, 21, 35, 27, 12, 31, 24, 18, 33])
x.mean(), np.median(x), x.std(ddof=1), np.percentile(x, [25, 50, 75])
x[x > 20]

A = np.array([[2, 1], [1, 3]])
np.linalg.inv(A); np.linalg.det(A); A @ A; np.linalg.eig(A)
```

**Line by line**

- `import numpy as np` loads the library under the short alias `np` (a universal convention).
- `np.array([[1, 2, 3], [4, 5, 6]])` builds a 2-D array from a list of lists: 2 rows and 3 columns.
- `a.ndim` is the number of dimensions (2). `a.shape` is the size of each dimension, (rows, cols) = (2, 3). `a.size` is the total number of elements (6). `a.dtype` is the element type (int64, a 64-bit integer).
- `a.reshape(3, 2)` gives the same 6 numbers laid out as 3 rows × 2 columns (the total must match). `a.T` is the **transpose** (rows become columns). `a.flatten()` gives a 1-D copy.
- `np.zeros((2, 2))` is a 2×2 array of 0.0. `np.ones(3)` is `[1., 1., 1.]`. `np.arange(0, 10, 2)` is like `range` but returns an array: `[0, 2, 4, 6, 8]`. `np.linspace(0, 1, 5)` gives **5 evenly spaced points including both ends**: `[0, .25, .5, .75, 1]`.
- `np.random.seed(42)` fixes the random-number generator, so "random" results are **reproducible** (the same every run). `np.random.randn(3)` draws 3 values from the standard normal $N(0, 1)$.
- `a + np.array([10, 20, 30])` is **broadcasting**: shape (2, 3) + shape (3,). NumPy compares shapes from the right, sees that 3 matches 3, and stretches the 1-D array across both rows. The result is `[[11, 22, 33], [14, 25, 36]]`.
- `a * 2` multiplies **every element** (element-wise). For matrix multiplication, use `@`.
- `x.mean()` gives 22.6. `np.median(x)` gives 22.5. `x.std(ddof=1)` is the **sample** SD (divides by $n-1$), 8.859. `np.percentile(x, [25, 50, 75])` gives the quartiles 15.75, 22.5, 30.
- `x[x > 20]` is **boolean masking**. `x > 20` gives an array of True/False, and indexing with it keeps only the True positions: `[21, 35, 27, 31, 24, 33]`.
- `np.linalg.inv(A)` is the matrix inverse. `np.linalg.det(A)` is the determinant ($2 \times 3 - 1 \times 1 = 5$). `A @ A` is the matrix product. `np.linalg.eig(A)` gives the eigenvalues and eigenvectors (used in PCA, Part 6).

> **`ddof` trap.** `np.std(x)` divides by $n$ (population SD) by default; pandas `df.std()` divides by $n-1$ (sample SD). `ddof` means "delta degrees of freedom": the divisor is $n - \text{ddof}$.

::: watch
**▶ Watch for Part 1 (Python and NumPy)**

1. **Harvard CS50P: "CS50's Introduction to Programming with Python"** (David Malan; free on YouTube and edX). Lectures 0–6 cover functions, conditionals, loops, exceptions, libraries and file I/O. The best structured beginner course.
2. **Corey Schafer: "Python OOP Tutorial 1: Classes and Instances"** and the rest of that 6-part series (inheritance, class methods, special/dunder methods, property decorators). This is exactly the material in §1.6.
3. **Corey Schafer: "Python Tutorial for Beginners"** playlist. Short videos on strings, lists, dictionaries, conditionals, loops and functions, for revising one topic at a time.
4. **Keith Galli: "Complete Python NumPy Tutorial (Creating Arrays, Indexing, Math, Statistics, Reshaping)"** (about 1 hour). Covers everything in §1.7.
5. Optional: **freeCodeCamp: "Learn Python – Full Course for Beginners"** if you prefer one long video.
:::
