"""
====================================================
PYTHON TESTING (ADVANCED NOTES)
====================================================

Why Testing?
----------------------------------------------------

✓ Finds bugs early
✓ Prevents breaking existing code
✓ Makes refactoring safer
✓ Improves code reliability
✓ Essential in professional projects

====================================================
1. UNITTEST
====================================================

Python's built-in testing framework.

Used to test individual functions and classes.

Import:

    import unittest

Example:

    def add(a, b):
        return a + b

    class TestMath(unittest.TestCase):
        def test_add(self):
            self.assertEqual(add(2, 3), 5)

Run:

    python -m unittest

Output:

    .
    ----------------------------------------------------------------------
    Ran 1 test

    OK


====================================================
2. PYTEST
====================================================

Most popular Python testing framework.

Advantages:

✓ Simpler syntax
✓ Easier to write
✓ Better output
✓ Industry standard

Install:

    pip install pytest

Example:

    def add(a, b):
        return a + b

    def test_add():
        assert add(2, 3) == 5

Run:

    pytest

Output:

    1 passed


Why Pytest?

    Less code
    Better readability
    Better plugin ecosystem

Modern projects usually prefer pytest.


====================================================
3. MOCKING
====================================================

Purpose:

✓ Replace real objects with fake objects
✓ Avoid API calls
✓ Avoid database access
✓ Test code in isolation

Tool:

    unittest.mock

Example:

Without Mock:

    get_weather()
    -> Calls real API

With Mock:

    get_weather()
    -> Returns fake response

Example:

    from unittest.mock import Mock

    api = Mock()
    api.get.return_value = "Success"

    print(api.get())

Output:

    Success

Used heavily in:

    APIs
    Databases
    External services
    File operations


====================================================
4. COVERAGE
====================================================

Purpose:

Measures how much of your code is tested.

Example:

Project:

    100 lines of code

Tests cover:

    80 lines

Coverage:

    80%

Install:

    pip install coverage

Run Tests:

    coverage run -m pytest

Generate Report:

    coverage report

Example Output:

    Name       Stmts   Miss  Cover
    --------------------------------
    main.py      50      5    90%

HTML Report:

    coverage html

Creates:

    htmlcov/

Open:

    htmlcov/index.html

View detailed coverage in browser.


====================================================
INDUSTRY STANDARD WORKFLOW
====================================================

Install:

    pip install pytest coverage

Run Tests:

    pytest

Run Coverage:

    coverage run -m pytest

View Report:

    coverage report

Generate HTML Report:

    coverage html


====================================================
WHAT SHOULD I LEARN?
====================================================

Must Know:

    ✓ pytest
    ✓ basic mocking
    ✓ coverage reports

Good To Know:

    ✓ unittest

Modern Industry Stack:

    pytest
    unittest.mock
    coverage


====================================================
ONE-LINE MEMORY TRICK
====================================================

unittest  → Built-in testing framework

pytest    → Modern and most popular testing framework

mocking   → Fake external dependencies for testing

coverage  → Measures how much code your tests cover

"""