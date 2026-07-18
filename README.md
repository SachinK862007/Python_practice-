#  Python Practice

> Getting the core Python concepts perfect, one by one — and actually understanding *how* the code works. (No AI shortcuts while learning!)

This repository is my personal playground for mastering Python fundamentals through hands-on practice. Every file here represents a concept I've worked through manually — reading the docs, writing the code, breaking it, and fixing it — rather than generating solutions with AI.

##  Why this repo exists

It's easy to ask an AI for a snippet and move on without understanding *why* it works. This repo is the opposite of that: a record of deliberate, concept-by-concept practice so the fundamentals actually stick.

##  What's inside

The repo is a flat collection of standalone Python scripts, each focused on a specific concept or exercise:

| Category | Files | What's being practiced |
|---|---|---|
| **OOP (Object-Oriented Programming)** | `oops_1.py` → `oops_15.py` | Classes, objects, attributes, `__init__`, methods, and progressively more advanced OOP ideas (inheritance, encapsulation, etc.) |
| **Data structures** | `list.py`, `fruits.py`, `len_n.py` | Lists, iteration, built-in functions like `len()` |
| **Functional / built-ins** | `map.py`, `mod.py` | `map()`, the modulo operator, and other built-in tools |
| **Math & numbers** | `maths1.py`, `number_sqrt.py` | Arithmetic operations, square roots, numeric logic |
| **Modules & imports** | `module.py` | Writing and importing custom modules |
| **Control flow** | `continue.py` | Loop control statements like `continue` |
| **Search / logic exercises** | `find.py` | Searching / lookup logic |
| **Testing scratch files** | `test.py`, `test1.py`, `test.txt` | General experimentation and scratch work |
| **Miscellaneous exercises** | `exp8.py`, `exp11.py`, `exp12.py` | Standalone concept exercises |

> Note: file names are exploratory (e.g. `exp8.py`, `test1.py`) since this started as an active learning log rather than a polished project. All roadmap levels below are now complete — going forward, scripts can be reorganized into level-based folders for easier navigation.

##  How to run

Each file is self-contained and can be run independently:

```bash
python3 oops_1.py
```

No external dependencies are required — everything here uses Python's standard library.

**Requirements:**
- Python 3.x

##  Topics covered so far

- Object-Oriented Programming (classes, objects, `self`, attributes, methods)
- Lists and list operations
- Built-in functions (`len`, `map`, etc.)
- Modules and imports
- Control flow (loops, `continue`)
- Basic math operations
- Search/lookup logic

## 🗺️ Learning Roadmap

I worked through Python in phases, from absolute basics to advanced internals and tooling. Each level built on the last — all levels below are now complete. 

### ✅ Level 0: Absolute Basics
- [x] Installing Python, `python` interpreter, IDLE / VS Code
- [x] Running scripts, `print()`, comments
- [x] Variables, naming conventions
- [x] Basic data types: `int`, `float`, `str`, `bool`
- [x] Type casting, `type()`
- [x] Operators: arithmetic, comparison, logical, assignment, bitwise
- [x] Strings: indexing, slicing, methods (`split`, `join`, `strip`, `replace`, `format`, f-strings)
- [x] User input: `input()`
- [x] Conditional statements: `if`, `elif`, `else`
- [x] Loops: `while`, `for`, `range()`, `break`, `continue`, `pass`
- [x] Basic data structures: `list`, `tuple`, `set`, `dict` — methods, comprehensions

### ✅ Level 1: Functions & Modules
- [x] Defining functions with `def`, parameters, `return`
- [x] Positional, keyword, default arguments, `*args`, `**kwargs`
- [x] Scope: local, global, `global` and `nonlocal` keywords
- [x] Lambda functions, `map`, `filter`, `reduce`
- [x] Modules and `import` system: `import`, `from … import`, `as`
- [x] Standard library overview: `math`, `random`, `datetime`, `os`, `sys`, `collections`

### ✅ Level 2: Object-Oriented Programming (OOP)
- [x] Classes and objects, `__init__`, `self`
- [x] Instance vs class variables, methods
- [x] Inheritance, multiple inheritance, MRO
- [x] Polymorphism, dunder methods (`__str__`, `__repr__`, `__add__`, etc.)
- [x] Properties (`@property`), setters and deleters
- [x] Class methods (`@classmethod`), static methods (`@staticmethod`)
- [x] Abstract base classes (`abc` module)
- [x] Encapsulation and name mangling

### ✅ Level 3: Error Handling & File I/O
- [x] `try`, `except`, `else`, `finally`
- [x] Raising exceptions, custom exception classes
- [x] File handling: `open`, reading/writing text and binary files
- [x] Context managers: `with` statement
- [x] Working with `os.path`, `pathlib`
- [x] Serialization: `json`, `pickle`, `csv`

### ✅ Level 4: Iterators, Generators, Decorators
- [x] Iterables vs iterators, `iter()`, `next()`
- [x] Creating generators with `yield`, generator expressions
- [x] Decorators: concept, wrapping functions, `@decorator`
- [x] Decorators with arguments, `functools.wraps`
- [x] Common decorators: `@staticmethod`, `@classmethod`, `@property`
- [x] Chain of decorators

### ✅ Level 5: Advanced Python Concepts
- [x] Comprehensions (list, dict, set, generator) — deep dive
- [x] Context managers: building your own with `__enter__`/`__exit__` or `contextlib`
- [x] Metaclasses: `type`, custom metaclasses, when (rarely) to use them
- [x] Descriptors: `__get__`, `__set__`, `__delete__`, building validators
- [x] Coroutines & `asyncio`: event loop, `async def`, `await`, tasks, `asyncio.gather()`, `aiohttp` for async HTTP
- [x] Threading & Multiprocessing: `threading`, `multiprocessing`, GIL limitations, `concurrent.futures`
- [x] Memory management: reference counting, garbage collection, `weakref`
- [x] Python internals: code objects, namespaces, frame objects, `inspect` module

### ✅ Level 6: Development Ecosystem & Tooling
- [x] Virtual environments (`venv`, `pipenv`, `poetry`)
- [x] Package management (`pip`, `uv`)
- [x] Linting & formatting (`pylint`, `flake8`, `black`, `isort`)
- [x] Testing: `unittest`, `pytest`, mocking, coverage
- [x] Debugging: `pdb`, `breakpoint()`, logging
- [x] Profiling: `cProfile`, `line_profiler`, memory profiling
- [x] Type checking: `mypy`, advanced type hints





---

⭐ If you're on a similar "learn Python the hard (but real) way" journey, feel free to fork this and follow along.
