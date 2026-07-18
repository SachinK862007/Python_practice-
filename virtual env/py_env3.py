# python with POETRY

"""
====================================================
POETRY NOTES (BEGINNER FRIENDLY)
====================================================

1. What is Poetry?
----------------------------------------------------

Poetry is a modern Python tool for:

✓ Virtual Environment Management
✓ Package Management
✓ Dependency Management
✓ Project Management

Think of Poetry as a more powerful and modern version of Pipenv.

Many professional Python projects use Poetry.


----------------------------------------------------
2. Install Poetry
----------------------------------------------------

Command:

    pip install poetry

Check Installation:

    poetry --version

Example Output:

    Poetry (version 2.x.x)


----------------------------------------------------
3. Create a New Project
----------------------------------------------------

Command:

    poetry new myproject

Example:

    poetry new myproject

Folder Structure:

    myproject/
    │
    ├── pyproject.toml
    ├── README.md
    ├── myproject/
    └── tests/

Important File:

    pyproject.toml

This stores project information and dependencies.


----------------------------------------------------
4. Use Poetry in Existing Project
----------------------------------------------------

Inside project folder:

    poetry init

Output:

    Creates pyproject.toml


----------------------------------------------------
5. Create Virtual Environment
----------------------------------------------------

Command:

    poetry install

Output:

    Creating virtual environment...
    Installing dependencies...

Poetry automatically creates and manages the environment.


----------------------------------------------------
6. Activate Environment
----------------------------------------------------

Command:

    poetry shell

Example:

    poetry shell

Output:

    Spawning shell...

Prompt becomes:

    (myproject) C:\Projects\myproject>


----------------------------------------------------
7. Install Packages
----------------------------------------------------

Command:

    poetry add requests

Example:

    poetry add requests

Output:

    Installing requests...
    Success

Dependency added to:

    pyproject.toml


----------------------------------------------------
8. Install Development Packages
----------------------------------------------------

Command:

    poetry add pytest --group dev

Used for:

    Testing
    Linting
    Development tools


----------------------------------------------------
9. Show Installed Packages
----------------------------------------------------

Command:

    poetry show

Example:

    requests
    pandas
    numpy
    pytest


----------------------------------------------------
10. Run Program Without Shell
----------------------------------------------------

Command:

    poetry run python main.py

Example:

    poetry run python app.py

Output:

    Hello World


----------------------------------------------------
11. Deactivate Environment
----------------------------------------------------

Command:

    exit

Example:

Before:

    (myproject) C:\Projects\myproject>

After:

    C:\Projects\myproject>


----------------------------------------------------
12. Remove Package
----------------------------------------------------

Command:

    poetry remove requests

Output:

    Removing requests...
    Success


----------------------------------------------------
13. Delete Environment
----------------------------------------------------

Find Environment:

    poetry env list

Delete Environment:

    poetry env remove python

Output:

    Deleted virtual environment


----------------------------------------------------
14. Complete Workflow Example
----------------------------------------------------

Install Poetry:

    pip install poetry

Create Project:

    poetry new myproject

Enter Folder:

    cd myproject

Install Dependencies:

    poetry install

Activate:

    poetry shell

Add Package:

    poetry add requests

Run Program:

    python main.py

Deactivate:

    exit

Delete Environment:

    poetry env remove python


----------------------------------------------------
Quick Commands Cheat Sheet
----------------------------------------------------

Install Poetry:

    pip install poetry

Create Project:

    poetry new myproject

Initialize Existing Project:

    poetry init

Create Environment:

    poetry install

Activate:

    poetry shell

Install Package:

    poetry add package_name

Install Dev Package:

    poetry add package_name --group dev

Run Program:

    poetry run python main.py

Show Packages:

    poetry show

Remove Package:

    poetry remove package_name

Deactivate:

    exit

Delete Environment:

    poetry env remove python

"""