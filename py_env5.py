"""
====================================================
LINTING & FORMATTING IN PYTHON
====================================================

Why Use Them?
----------------------------------------------------

✓ Improve code quality
✓ Find mistakes early
✓ Maintain coding standards
✓ Make code easier to read
✓ Keep team code consistent

----------------------------------------------------
1. PYLINT
----------------------------------------------------

Purpose:

✓ Finds errors
✓ Checks code quality
✓ Suggests improvements

Install:

    pip install pylint

Run:

    pylint main.py

Example:

Before:

    x=10
    print(x)

Output:

    Missing module docstring
    Missing whitespace around operator

Pylint gives a score:

    Your code has been rated at 8.50/10


----------------------------------------------------
2. FLAKE8
----------------------------------------------------

Purpose:

✓ Finds syntax issues
✓ Finds style violations
✓ Checks PEP 8 rules

Install:

    pip install flake8

Run:

    flake8 main.py

Example:

Before:

    x=10
    print(x)

Output:

    E225 missing whitespace around operator

Flake8 is lighter and faster than Pylint.


----------------------------------------------------
3. BLACK
----------------------------------------------------

Purpose:

✓ Automatically formats code
✓ No manual styling needed

Install:

    pip install black

Run:

    black main.py

Example:

Before:

    def add(a,b):return a+b

After:

    def add(a, b):
        return a + b

Black changes the code automatically.


----------------------------------------------------
4. ISORT
----------------------------------------------------

Purpose:

✓ Automatically sorts imports

Install:

    pip install isort

Run:

    isort main.py

Example:

Before:

    import requests
    import os
    import pandas

After:

    import os

    import pandas
    import requests

Keeps imports clean and organized.


----------------------------------------------------
Most Common Industry Setup
----------------------------------------------------

Formatting:

    black

Import Sorting:

    isort

Linting:

    flake8
    or
    pylint

Many teams use:

    black + isort + flake8

or

    black + isort + pylint


----------------------------------------------------
Quick Commands
----------------------------------------------------

Install:

    pip install pylint flake8 black isort

Lint:

    pylint main.py

Lint:

    flake8 main.py

Format:

    black .

Sort Imports:

    isort .

Format Entire Project:

    black .
    isort .


----------------------------------------------------
Industry Summary (2026)
----------------------------------------------------

Must Know:
    ✓ black
    ✓ isort

Common:
    ✓ flake8

Advanced:
    ✓ pylint

Most Popular Combination:

    black + isort + flake8

"""

"""
Pylint  → Finds code quality issues
Flake8  → Finds style and syntax issues
Black   → Formats code automatically
isort   → Sorts imports automatically

"""