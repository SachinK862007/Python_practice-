# python using VENV

"""
====================================================
PYTHON VIRTUAL ENVIRONMENT (venv) NOTES
====================================================

1. What is a Virtual Environment (venv)?
----------------------------------------------------

A Virtual Environment (venv) is an isolated Python environment created for a specific project.

It allows each project to have its own packages and dependencies without affecting other Python projects on your computer.

Why use venv?

✓ Prevents package conflicts between projects
✓ Keeps project dependencies separate
✓ Makes projects easier to share and deploy
✓ Allows different projects to use different package versions

Example:

Project A:
    Django 5.2

Project B:
    Django 4.2

Without venv:
    Conflict may occur

With venv:
    Both projects work independently


----------------------------------------------------
2. Create a Virtual Environment
----------------------------------------------------

Command:

    python -m venv myenv

Example:

    python -m venv myenv

After running:

    Project/
    │
    ├── myenv/
    │   ├── Scripts/
    │   ├── Lib/
    │   ├── Include/
    │   └── pyvenv.cfg
    │
    └── main.py

A folder named "myenv" is created.


----------------------------------------------------
3. Activate the Virtual Environment
----------------------------------------------------

Windows (CMD):

    myenv\Scripts\activate

Windows (PowerShell):

    .\myenv\Scripts\Activate.ps1

Git Bash:

    source myenv/Scripts/activate

Before activation:

    C:\Projects\MyApp>

After activation:

    (myenv) C:\Projects\MyApp>

The name inside brackets shows the active virtual environment.


----------------------------------------------------
4. Install Packages Inside venv
----------------------------------------------------

Command:

    pip install requests

Example:

    pip install requests

Output:

    Collecting requests
    Installing collected packages...
    Successfully installed requests

Check installed packages:

    pip list

Example:

    Package      Version
    ------------ -------
    requests     2.32.0
    pip          25.1


----------------------------------------------------
5. How Packages Work in venv
----------------------------------------------------

Suppose you install:

    pip install pandas

It is installed only inside:

    myenv/Lib/site-packages/

Other projects cannot access it.

Example:

Project A:

    (myenv)
    pip install pandas

Project B:

    (env2)
    pip list

Output:

    pandas NOT FOUND

Reason:
Each virtual environment has its own package storage.


----------------------------------------------------
6. Save Installed Packages
----------------------------------------------------

Command:

    pip freeze > requirements.txt

Example:

    requests==2.32.0
    pandas==2.3.0

Install the same packages later:

    pip install -r requirements.txt


----------------------------------------------------
7. Deactivate Virtual Environment
----------------------------------------------------

Command:

    deactivate

Before:

    (myenv) C:\Projects\MyApp>

After:

    C:\Projects\MyApp>

The environment is no longer active.


----------------------------------------------------
8. Create Another Virtual Environment
----------------------------------------------------

Command:

    python -m venv env2

Example Folder Structure:

    Project/
    │
    ├── myenv/
    ├── env2/
    └── main.py

Activate env2:

    env2\Scripts\activate

Output:

    (env2) C:\Projects\MyApp>


----------------------------------------------------
9. Delete a Virtual Environment
----------------------------------------------------

First deactivate:

    deactivate

Then delete the folder.

CMD:

    rmdir /s myenv

PowerShell:

    Remove-Item myenv -Recurse -Force

Or simply:

    Right Click → Delete Folder

After deletion:

    Project/
    │
    └── main.py

The virtual environment is completely removed.


----------------------------------------------------
10. Rename a Virtual Environment
----------------------------------------------------

Best Practice:

Do NOT rename manually.

Instead:

Step 1:

    deactivate

Step 2:

    delete old environment

    rmdir /s myenv

Step 3:

    create new one

    python -m venv newenv

Step 4:

    activate

    newenv\Scripts\activate

Output:

    (newenv) C:\Projects\MyApp>

This avoids path-related issues.


----------------------------------------------------
11. Check Python Version Inside venv
----------------------------------------------------

Command:

    python --version

Example:

    Python 3.13.5


----------------------------------------------------
12. Check Installed Packages
----------------------------------------------------

Command:

    pip list

Example:

    Package      Version
    ------------ -------
    requests     2.32.0
    pandas       2.3.0


----------------------------------------------------
13. Upgrade a Package
----------------------------------------------------

Command:

    pip install --upgrade requests

Example:

    Successfully installed requests-2.32.1


----------------------------------------------------
14. Uninstall a Package
----------------------------------------------------

Command:

    pip uninstall requests

Output:

    Proceed (Y/n)? Y

    Successfully uninstalled requests


----------------------------------------------------
15. Complete Workflow Example
----------------------------------------------------

Create Environment:

    python -m venv myenv

Activate:

    myenv\Scripts\activate

Output:

    (myenv) C:\Projects\MyApp>

Install Package:

    pip install requests

Check:

    pip list

Save Requirements:

    pip freeze > requirements.txt

Deactivate:

    deactivate

Output:

    C:\Projects\MyApp>

Delete Environment:

    rmdir /s myenv


----------------------------------------------------
Quick Commands Cheat Sheet
----------------------------------------------------

Create venv:

    python -m venv myenv

Activate (CMD):

    myenv\Scripts\activate

Activate (Git Bash):

    source myenv/Scripts/activate

Deactivate:

    deactivate

Install package:

    pip install package_name

Show packages:

    pip list

Save packages:

    pip freeze > requirements.txt

Install from requirements:

    pip install -r requirements.txt

Uninstall package:

    pip uninstall package_name

Delete venv:

    rmdir /s myenv

Create another venv:

    python -m venv env2

"""
