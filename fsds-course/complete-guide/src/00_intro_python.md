---
title: "Data Science & Generative AI: The Complete Course Guide"
subtitle: "Everything from the FSDS + Gen AI course (Mr Omkar, NareshIT), plus SQL, Power BI and Tableau, with worked maths and code"
author: "Study guide for Sai Vanam"
date: "December 2026"
---

# How to use this guide {.unnumbered}

This guide follows the order of the course. It starts with Python, then statistics, then data, and ends with machine learning, deep learning and generative AI. Every section has three parts:

1. **Idea.** What the method is and why it exists.
2. **Maths.** Every formula, with a small worked example done by hand, step by step. Every number was checked by running it in Python.
3. **Code.** The minimal Python (or SQL / DAX) you would actually write.

> **Where an example comes from.** Wherever possible the worked examples are the *same ones used in class*: the Hours–Grade OLS table, the "buys a computer" Gini table, the illness AdaBoost table, the salary gradient-boost table, the 4.30 customer-service z-test, and so on. Where the class notes had an arithmetic slip, this guide gives the corrected value and says so.

## Checklist: is everything covered? {.unnumbered}

You asked whether these four areas are covered. Here is what your course files contain and what this guide adds.

| Area | In your course files? | In this guide |
|---|---|---|
| **SQL**: collecting and managing data from databases | *Partly*: SQL Server installation, a SQLite session, and an LLM "text-to-SQL" app. There is no full SQL module. | **Part 3**: a full SQL course (SELECT → JOINs → GROUP BY → subqueries → CTEs → window functions → Python + SQL), every query run with its output shown |
| **Data analysis**: cleaning, analysing, understanding data | **Yes**: Statistics sessions 1–12 and EDA sessions 1–8 | **Parts 2 and 4** |
| **Data visualisation**: Power BI / Tableau | *Partly*: matplotlib/seaborn inside the EDA notebooks. **No Power BI or Tableau material.** | **Part 5**: matplotlib/seaborn, then full Power BI (Power Query, data modelling, DAX with worked examples) and Tableau (dimensions/measures, calculated fields, LOD expressions, dashboards) |
| **Machine learning, deep learning, LLMs** | **Yes**: ML notes, DL notes, GenAI-LangChain-RAG notebooks | **Parts 6–9** |

## The data science project life cycle (the course's six steps) {.unnumbered}

Mr Omkar starts almost every ML note with the same six steps. Keep this list in mind; every part of this guide slots into one of them.

| Step | What happens | Guide part |
|---|---|---|
| 1. Read the data | CSV/Excel, SQL database, GitHub, APIs | 3, 4 |
| 2. Pre-process (EDA) | Clean, impute, encode, scale, transform, select features | 2, 4 |
| 3. Model development | Choose and train an algorithm | 6, 8, 9 |
| 4. Model evaluation | Regression and classification metrics | 6 |
| 5. Hyperparameter tuning | Grid/random search, cross-validation | 6 |
| 6. Deployment | Pickle → Flask/FastAPI → Streamlit → Docker → cloud | 7 |



# Part 1: Python foundations

The course spends about 16 sessions on core Python, then OOP and NumPy. This part is a compact reference with the points examiners and interviewers like to probe.

## Variables, data types and type casting

Python is **dynamically typed**: a variable is a name bound to an object, and the object carries the type.

```python
a = 10          # int
b = 10.5        # float
c = "Sai"       # str
d = True        # bool (a subclass of int: True + True == 2)
e = 3 + 4j      # complex
print(type(a), type(b), type(c), type(d), type(e))

# Type casting (explicit conversion)
int("25")       # 25
float("3.5")    # 3.5
int(9.99)       # 9   (truncates toward zero, does NOT round)
str(100)        # '100'
bool(0), bool(""), bool([])   # (False, False, False): "falsy" values
list("abc")     # ['a', 'b', 'c']
```

**Mutable vs immutable.** `int, float, str, tuple, bool` are immutable; `list, dict, set` are mutable. That is why `s = "abc"; s[0] = "z"` raises `TypeError`, while `L[0] = "z"` is fine.

## Operators, conditionals, loops

```python
# Arithmetic: + - * / // % **
7 / 2, 7 // 2, 7 % 2, 2 ** 10      # (3.5, 3, 1, 1024)

marks = 72
if marks >= 75:
    grade = "Distinction"
elif marks >= 60:
    grade = "First class"
else:
    grade = "Pass"

for i in range(1, 6):          # 1..5
    if i == 3:
        continue               # skip 3
    print(i, end=" ")          # 1 2 4 5

n = 5; fact = 1
while n > 0:                    # factorial with while
    fact *= n; n -= 1
print(fact)                     # 120
```

## Functions, `*args`, `**kwargs`, lambda

```python
def area(length, width=1):          # default argument
    """Return the area of a rectangle."""
    return length * width

def total(*args):                   # any number of positional arguments -> tuple
    return sum(args)

def profile(**kwargs):              # any number of keyword arguments -> dict
    return ", ".join(f"{k}={v}" for k, v in kwargs.items())

square = lambda x: x ** 2           # anonymous one-line function
print(area(3, 4), total(1, 2, 3), profile(name="Sai", year=3), square(9))
# 12 6 name=Sai, year=3 81

# map / filter / sorted with lambda
nums = [5, 2, 9, 1]
list(map(lambda x: x * 10, nums))        # [50, 20, 90, 10]
list(filter(lambda x: x % 2 == 1, nums)) # [5, 9, 1]
sorted([("a", 3), ("b", 1)], key=lambda t: t[1])   # [('b', 1), ('a', 3)]
```

## Strings, lists, list comprehension, dictionaries

```python
s = "Data Science"
s.lower(), s.upper(), s.split(), s.replace("Data", "AI"), s[::-1], s[0:4]
# ('data science', 'DATA SCIENCE', ['Data', 'Science'], 'AI Science', 'ecneicS ataD', 'Data')
f"{s} has {len(s)} characters"            # f-string

L = [3, 1, 4, 1, 5]
L.append(9); L.extend([2, 6]); L.insert(0, 0); L.remove(1); L.pop()
L.sort(); L                                 # [0, 1, 2, 3, 4, 5, 9]

squares = [x**2 for x in range(10) if x % 2 == 0]   # [0, 4, 16, 36, 64]
matrix  = [[i * j for j in range(3)] for i in range(3)]

d = {"name": "Sai", "modules": 3}
d["year"] = 3                       # add a key
d.get("gpa", "n/a")                 # safe access -> 'n/a'
for k, v in d.items(): print(k, v)
{w: len(w) for w in ["ml", "dl", "genai"]}   # dict comprehension
```

## Error handling

```python
try:
    x = int(input("Number: "))
    print(10 / x)
except ValueError:
    print("Not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("No error")          # runs only if no exception
finally:
    print("Always runs")       # clean-up: close files, connections
```

## Object-oriented programming (OOP)

A **class** is a blueprint and an **object** is an instance. The four pillars are **encapsulation** (bundle data with methods), **inheritance** (reuse a parent class), **polymorphism** (the same method name behaves differently) and **abstraction** (hide details).

```python
class Model:
    def __init__(self, name):          # constructor
        self.name = name               # instance attribute
        self._trained = False          # "protected" by convention

    def fit(self, X, y):
        self._trained = True
        return self

    def describe(self):
        return f"{self.name} (trained={self._trained})"

class LinearModel(Model):              # single inheritance
    def describe(self):                # method overriding (polymorphism)
        return "Linear: " + super().describe()

m = LinearModel("OLS").fit([[1]], [2])
print(m.describe())                    # Linear: OLS (trained=True)
```

The course also shows **multilevel** inheritance (A → B → C) and **multiple** inheritance (`class C(A, B)`). With multiple inheritance, Python uses the **MRO** (method resolution order, `C.__mro__`) to decide which parent's method wins: left to right, depth-first, with each class appearing once.

## NumPy

NumPy arrays are fixed-type, contiguous blocks of memory. Operations are **vectorised** (run in C), which is roughly 10–100× faster than Python loops.

```python
import numpy as np
a = np.array([[1, 2, 3], [4, 5, 6]])
a.ndim, a.shape, a.size, a.dtype        # (2, (2, 3), 6, dtype('int64'))
a.reshape(3, 2); a.T; a.flatten()

np.zeros((2, 2)); np.ones(3); np.arange(0, 10, 2); np.linspace(0, 1, 5)
np.random.seed(42); np.random.randn(3)  # standard normal samples

# Broadcasting: shapes are compared from the right; size-1 dims stretch
a + np.array([10, 20, 30])              # adds the row to each row
a * 2                                   # element-wise

# Statistics (Session 3 of the NumPy notes)
x = np.array([15, 10, 21, 35, 27, 12, 31, 24, 18, 33])
x.mean(), np.median(x), x.std(ddof=1), np.percentile(x, [25, 50, 75])
# (22.6, 22.5, 8.859..., array([15.75, 22.5 , 30.  ]))

# Boolean masking
x[x > 20]                               # array([21, 35, 27, 31, 24, 33])

# Linear algebra
A = np.array([[2, 1], [1, 3]])
np.linalg.inv(A); np.linalg.det(A); A @ A; np.linalg.eig(A)
```

> **`ddof` trap.** `np.std(x)` divides by $n$ (population SD) by default; pandas `df.std()` divides by $n-1$ (sample SD). Always state which one you used.


