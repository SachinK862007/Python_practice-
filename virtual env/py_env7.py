"""
====================================================
PYTHON DEBUGGING & LOGGING (ADVANCED NOTES)
====================================================

Why Debugging?
----------------------------------------------------

✓ Find bugs faster
✓ Inspect variables during execution
✓ Understand program flow
✓ Troubleshoot production issues

====================================================
1. BREAKPOINT()
====================================================

Built-in Python debugging function.

Pauses program execution at a specific line.

Example:

    x = 10
    y = 20

    breakpoint()

    result = x + y

When execution reaches:

    breakpoint()

Python enters debug mode.

Useful Commands:

    n      → Next line
    c      → Continue
    q      → Quit
    p x    → Print variable x

Example:

    (Pdb) p x

Output:

    10

Recommended for quick debugging.


====================================================
2. PDB (PYTHON DEBUGGER)
====================================================

Python's built-in debugger.

Import:

    import pdb

Example:

    import pdb

    x = 10
    y = 20

    pdb.set_trace()

    result = x + y

Program pauses at:

    pdb.set_trace()

Useful Commands:

    n      → Next line

    s      → Step into function

    c      → Continue execution

    q      → Quit debugger

    p var  → Print variable

    l      → Show current code

Example:

    (Pdb) p y

Output:

    20

pdb provides more control than print() debugging.


====================================================
3. LOGGING
====================================================

Purpose:

✓ Track application events
✓ Debug production systems
✓ Record errors and warnings
✓ Replace excessive print() statements

Import:

    import logging

Basic Setup:

    import logging

    logging.basicConfig(level=logging.INFO)

Log Messages:

    logging.debug("Debug message")

    logging.info("Information")

    logging.warning("Warning")

    logging.error("Error occurred")

    logging.critical("Critical failure")

Example Output:

    INFO: Information

    WARNING: Warning

    ERROR: Error occurred


====================================================
LOGGING LEVELS
====================================================

DEBUG

    Detailed debugging information

INFO

    General application events

WARNING

    Something unexpected happened

ERROR

    Operation failed

CRITICAL

    Serious application failure


====================================================
SAVE LOGS TO FILE
====================================================

Example:

    logging.basicConfig(
        filename="app.log",
        level=logging.INFO
    )

Output File:

    app.log

Contents:

    INFO: Application started
    ERROR: Database connection failed


====================================================
INDUSTRY STANDARD USAGE
====================================================

Development:

    breakpoint()
    pdb

Production:

    logging

Most companies avoid:

    print()

because logs are easier to track and monitor.


====================================================
WHAT SHOULD I LEARN?
====================================================

Must Know:

    ✓ breakpoint()
    ✓ logging

Good To Know:

    ✓ pdb

Professional Workflow:

    Development:
        breakpoint()

    Debugging Complex Issues:
        pdb

    Production Applications:
        logging


====================================================
ONE-LINE MEMORY TRICK
====================================================

breakpoint() → Pause and inspect code

pdb          → Interactive Python debugger

logging      → Professional replacement for print()

"""