"""
====================================================
PYTHON TYPE CHECKING & ADVANCED TYPE HINTS
====================================================

Why Type Checking?
----------------------------------------------------

✓ Catch bugs before running code
✓ Improve code readability
✓ Better IDE autocomplete
✓ Easier maintenance in large projects
✓ Common in professional codebases

====================================================
1. MYPY
====================================================

Most popular static type checker for Python.

Purpose:

✓ Checks type hints without running code
✓ Finds type-related bugs early

Install:

    pip install mypy

Example:

    def add(a: int, b: int) -> int:
        return a + b

Run:

    mypy main.py

Output:

    Success: no issues found

Example Error:

    def add(a: int, b: int) -> int:
        return "hello"

Output:

    error: Incompatible return value type


====================================================
2. BASIC TYPE HINTS
====================================================

Variable:

    age: int = 20

String:

    name: str = "Sachin"

Boolean:

    is_active: bool = True

Float:

    price: float = 99.99


====================================================
3. FUNCTION TYPE HINTS
====================================================

Example:

    def greet(name: str) -> str:
        return f"Hello {name}"

Meaning:

    name must be str
    return value must be str


====================================================
4. COLLECTION TYPES
====================================================

List:

    list[int]

Example:

    numbers: list[int] = [1, 2, 3]

Dictionary:

    dict[str, int]

Example:

    marks: dict[str, int] = {
        "Math": 90
    }

Tuple:

    tuple[int, str]

Example:

    student: tuple[int, str] = (1, "Sachin")

Set:

    set[str]


====================================================
5. OPTIONAL
====================================================

Value may be None.

Import:

    from typing import Optional

Example:

    def find_user(
        name: str
    ) -> Optional[str]:
        return None


====================================================
6. UNION
====================================================

Multiple valid types.

Import:

    from typing import Union

Example:

    value: Union[int, str]

Modern Syntax:

    value: int | str


====================================================
7. ANY
====================================================

Accepts any type.

Import:

    from typing import Any

Example:

    data: Any

Use sparingly because it disables type checking.


====================================================
8. GENERIC TYPES
====================================================

Used for reusable type-safe code.

Example:

    from typing import TypeVar

    T = TypeVar("T")

    def first(items: list[T]) -> T:
        return items[0]

Advanced topic used in libraries.


====================================================
9. ADVANCED TYPE LINTING
====================================================

Run Type Checking:

    mypy main.py

Strict Mode:

    mypy --strict main.py

Strict mode detects:

✓ Missing type hints
✓ Wrong return types
✓ Incorrect assignments
✓ Unsafe code patterns

Common in large codebases.


====================================================
10. PYPROJECT.TOML CONFIG
====================================================

Example:

    [tool.mypy]

    strict = true

This automatically enables strict checks.


====================================================
INDUSTRY STANDARD STACK
====================================================

Formatting:

    black

Import Sorting:

    isort

Linting:

    flake8
    or
    pylint

Type Checking:

    mypy


====================================================
WHAT SHOULD I LEARN?
====================================================

Must Know:

    ✓ Function type hints
    ✓ list[int]
    ✓ dict[str, int]
    ✓ Optional
    ✓ Union
    ✓ mypy

Advanced:

    ✓ Generics
    ✓ Strict mode


====================================================
MOST IMPORTANT COMMANDS
====================================================

Install:

    pip install mypy

Run:

    mypy main.py

Strict Mode:

    mypy --strict main.py


====================================================
ONE-LINE MEMORY TRICK
====================================================

Type Hints → Describe expected types

mypy       → Checks type hints before execution

Optional   → Value can be None

Union      → Multiple valid types

Any        → Accept any type

Strict Mode → Maximum type safety

"""