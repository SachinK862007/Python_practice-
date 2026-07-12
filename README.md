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

> Note: file names are exploratory (e.g. `exp8.py`, `test1.py`) since this is an active learning log rather than a polished project. These files map roughly to **Levels 0–2** in the roadmap below — now moving on to **Level 3**, with new scripts to be organized into level-based folders.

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

##  Learning Roadmap

I'm working through Python in phases, from absolute basics to advanced internals and tooling. Each level builds on the last. Checkboxes get marked off as a topic is practiced and understood — not just read.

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

### 🟡 Level 3: Error Handling & File I/O
- [ ] `try`, `except`, `else`, `finally`
- [ ] Raising exceptions, custom exception classes
- [ ] File handling: `open`, reading/writing text and binary files
- [ ] Context managers: `with` statement
- [ ] Working with `os.path`, `pathlib`
- [ ] Serialization: `json`, `pickle`, `csv`

### 🔲 Level 4: Iterators, Generators, Decorators
- [ ] Iterables vs iterators, `iter()`, `next()`
- [ ] Creating generators with `yield`, generator expressions
- [ ] Decorators: concept, wrapping functions, `@decorator`
- [ ] Decorators with arguments, `functools.wraps`
- [ ] Common decorators: `@staticmethod`, `@classmethod`, `@property`
- [ ] Chain of decorators

### 🔲 Level 5: Advanced Python Concepts
- [ ] Comprehensions (list, dict, set, generator) — deep dive
- [ ] Context managers: building your own with `__enter__`/`__exit__` or `contextlib`
- [ ] Metaclasses: `type`, custom metaclasses, when (rarely) to use them
- [ ] Descriptors: `__get__`, `__set__`, `__delete__`, building validators
- [ ] Coroutines & `asyncio`: event loop, `async def`, `await`, tasks, `asyncio.gather()`, `aiohttp` for async HTTP
- [ ] Threading & Multiprocessing: `threading`, `multiprocessing`, GIL limitations, `concurrent.futures`
- [ ] Memory management: reference counting, garbage collection, `weakref`
- [ ] Python internals: code objects, namespaces, frame objects, `inspect` module

### 🔲 Level 6: Development Ecosystem & Tooling
- [ ] Virtual environments (`venv`, `pipenv`, `poetry`)
- [ ] Package management (`pip`, `uv`)
- [ ] Linting & formatting (`pylint`, `flake8`, `black`, `isort`)
- [ ] Testing: `unittest`, `pytest`, mocking, coverage
- [ ] Debugging: `pdb`, `breakpoint()`, logging
- [ ] Profiling: `cProfile`, `line_profiler`, memory profiling
- [ ] Type checking: `mypy`, advanced type hints

**Legend:** ✅ Done · 🟡 In progress · 🔲 Not started yet

> As I move through each level, I'll organize the corresponding scripts into folders (e.g. `level-0-basics/`, `level-2-oop/`) so the repo structure mirrors this roadmap.



