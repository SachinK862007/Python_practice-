# python with PIPENV

"""
====================================================
PIPENV NOTES (BEGINNER FRIENDLY)
====================================================

1. What is Pipenv?
----------------------------------------------------

Pipenv is a tool that combines:

✓ Virtual Environment Management
✓ Package Management

Instead of using:

    python -m venv
    pip install

Pipenv handles both together.

Think of Pipenv as:

    venv + pip = Pipenv


----------------------------------------------------
2. Install Pipenv
----------------------------------------------------

Command:

    pip install pipenv

Check Installation:

    pipenv --version

Example Output:

    pipenv, version 2024.x.x


----------------------------------------------------
3. Create a New Environment
----------------------------------------------------

Command:

    pipenv install

Example:

    C:\Projects\MyApp> pipenv install

Output:

    Creating virtual environment...
    Successfully created virtual environment

Files Created:

    Project/
    │
    ├── Pipfile
    ├── Pipfile.lock
    └── main.py

Pipfile:
    Stores project dependencies

Pipfile.lock:
    Stores exact package versions


----------------------------------------------------
4. Activate the Environment
----------------------------------------------------

Command:

    pipenv shell

Example:

    C:\Projects\MyApp> pipenv shell

Output:

    Launching subshell...

Prompt changes to:

    (MyApp) C:\Projects\MyApp>

Environment is now active.


----------------------------------------------------
5. Install Packages
----------------------------------------------------

Command:

    pipenv install requests

Example:

    pipenv install requests

Output:

    Installing requests...
    Success

Pipfile updates automatically.


----------------------------------------------------
6. Install Development Packages
----------------------------------------------------

Example:

    pipenv install pytest --dev

Used for:

    Testing
    Development tools

Not required when deploying.


----------------------------------------------------
7. Show Installed Packages
----------------------------------------------------

Command:

    pipenv graph

Example:

    requests
      ├── certifi
      ├── urllib3
      └── charset-normalizer


----------------------------------------------------
8. Run Python Without Activating Shell
----------------------------------------------------

Command:

    pipenv run python main.py

Example:

    pipenv run python app.py

Output:

    Hello World

Useful when you don't want to enter the shell.


----------------------------------------------------
9. Deactivate Environment
----------------------------------------------------

Command:

    exit

Example:

Before:

    (MyApp) C:\Projects\MyApp>

After:

    C:\Projects\MyApp>


----------------------------------------------------
10. Remove a Package
----------------------------------------------------

Command:

    pipenv uninstall requests

Output:

    Successfully removed requests


----------------------------------------------------
11. Delete Entire Environment
----------------------------------------------------

Command:

    pipenv --rm

Output:

    Removing virtual environment...
    Success

Environment deleted.


----------------------------------------------------
12. Complete Workflow Example
----------------------------------------------------

Install Pipenv:

    pip install pipenv

Create Environment:

    pipenv install

Activate:

    pipenv shell

Install Package:

    pipenv install requests

Run Program:

    python main.py

Deactivate:

    exit

Delete Environment:

    pipenv --rm


----------------------------------------------------
Quick Commands Cheat Sheet
----------------------------------------------------

Install Pipenv:

    pip install pipenv

Create Environment:

    pipenv install

Activate:

    pipenv shell

Install Package:

    pipenv install package_name

Install Dev Package:

    pipenv install package_name --dev

Run Program:

    pipenv run python main.py

Show Packages:

    pipenv graph

Remove Package:

    pipenv uninstall package_name

Deactivate:

    exit

Delete Environment:

    pipenv --rm

"""