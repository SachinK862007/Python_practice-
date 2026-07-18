"""
====================================================
PIP AND UV NOTES (BEGINNER FRIENDLY)
====================================================

1. What is pip?
----------------------------------------------------

pip is Python's default package manager.

It is used to:

✓ Install packages
✓ Update packages
✓ Remove packages
✓ Manage project dependencies

Example:

    pip install requests

This downloads and installs the requests package.


----------------------------------------------------
2. Check pip Version
----------------------------------------------------

Command:

    pip --version

Example Output:

    pip 25.1 from ...


----------------------------------------------------
3. Install a Package
----------------------------------------------------

Command:

    pip install requests

Example:

    pip install requests

Output:

    Successfully installed requests


----------------------------------------------------
4. Show Installed Packages
----------------------------------------------------

Command:

    pip list

Example:

    Package      Version
    ------------ -------
    requests     2.32.0
    pandas       2.3.0


----------------------------------------------------
5. Upgrade a Package
----------------------------------------------------

Command:

    pip install --upgrade requests

Output:

    Successfully installed requests-2.32.1


----------------------------------------------------
6. Remove a Package
----------------------------------------------------

Command:

    pip uninstall requests

Output:

    Successfully uninstalled requests


----------------------------------------------------
7. Save Project Dependencies
----------------------------------------------------

Command:

    pip freeze > requirements.txt

Example requirements.txt:

    requests==2.32.0
    pandas==2.3.0

Install all packages later:

    pip install -r requirements.txt


----------------------------------------------------
8. What is uv?
----------------------------------------------------

uv is a modern Python package manager.

Created to be:

✓ Faster than pip
✓ Faster than venv
✓ Simpler project management
✓ Modern replacement for many Python tools

Think of it as:

    pip + venv + speed


----------------------------------------------------
9. Install uv
----------------------------------------------------

Command:

    pip install uv

Check Version:

    uv --version


----------------------------------------------------
10. Install a Package Using uv
----------------------------------------------------

Command:

    uv add requests

Output:

    Installed requests


----------------------------------------------------
11. Create a Virtual Environment
----------------------------------------------------

Command:

    uv venv

Output:

    Creating virtual environment...

A .venv folder is created.


----------------------------------------------------
12. Activate Environment
----------------------------------------------------

Windows:

    .venv\Scripts\activate

Output:

    (.venv) C:\Project>


----------------------------------------------------
13. Run Python Program
----------------------------------------------------

Command:

    uv run main.py

Example:

    uv run app.py


----------------------------------------------------
14. Remove Package
----------------------------------------------------

Command:

    uv remove requests

Output:

    Removed requests


----------------------------------------------------
15. Why People Like uv
----------------------------------------------------

✓ Very fast

✓ Modern

✓ Creates virtual environments

✓ Installs packages quickly

✓ Replaces several tools

✓ Becoming popular in new projects


----------------------------------------------------
Quick Commands Cheat Sheet
----------------------------------------------------

PIP

Install Package:

    pip install package_name

Show Packages:

    pip list

Upgrade Package:

    pip install --upgrade package_name

Remove Package:

    pip uninstall package_name

Save Dependencies:

    pip freeze > requirements.txt

Install From File:

    pip install -r requirements.txt


UV

Create Environment:

    uv venv

Install Package:

    uv add package_name

Remove Package:

    uv remove package_name

Run Program:

    uv run main.py

Check Version:

    uv --version


----------------------------------------------------
Beginner Summary
----------------------------------------------------

pip:
    Traditional Python package manager.
    Stable and used everywhere.

uv:
    Modern and much faster alternative.
    Can manage packages and virtual environments.

For beginners:
    Learn pip first.

For modern projects:
    Learn uv after understanding pip.

Knowing pip makes learning uv very easy.

"""