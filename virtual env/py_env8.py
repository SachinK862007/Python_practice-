"""
====================================================
PYTHON PROFILING & PERFORMANCE ANALYSIS
====================================================

Why Profiling?
----------------------------------------------------

✓ Find slow code
✓ Optimize performance
✓ Detect bottlenecks
✓ Reduce memory usage
✓ Improve application speed

====================================================
1. CPROFILE
====================================================

Python's built-in profiler.

Purpose:

✓ Measure function execution time
✓ Find slow functions
✓ Identify performance bottlenecks

Import:

    import cProfile

Example:

    import cProfile

    def main():
        total = sum(range(1000000))

    cProfile.run("main()")

Output Example:

    ncalls  tottime  percall  cumtime
    1       0.01     0.01     0.02

Key Terms:

    ncalls  → Number of function calls

    tottime → Time spent inside function

    cumtime → Total time including sub-functions

Run Entire Script:

    python -m cProfile app.py

Most commonly used profiler.


====================================================
2. LINE_PROFILER
====================================================

Purpose:

✓ Measure execution time line by line
✓ Find exact slow lines of code

Install:

    pip install line_profiler

Example:

    @profile
    def calculate():
        total = 0

        for i in range(1000000):
            total += i

Run:

    kernprof -l -v app.py

Output Example:

    Line #    Time
    ----------------
    5         0.001
    6         0.240

Shows exactly which line is slow.

Useful when cProfile identifies a slow function.


====================================================
3. MEMORY PROFILING
====================================================

Purpose:

✓ Measure memory usage
✓ Detect memory leaks
✓ Optimize RAM consumption

Install:

    pip install memory-profiler

Example:

    from memory_profiler import profile

    @profile
    def calculate():
        numbers = [x for x in range(100000)]

Run:

    python -m memory_profiler app.py

Output Example:

    Line #    Mem Usage
    -------------------
    5         25 MiB
    6         32 MiB

Shows memory consumed by each line.


====================================================
INDUSTRY WORKFLOW
====================================================

Step 1:

    cProfile

Find slow functions.

Step 2:

    line_profiler

Find slow lines.

Step 3:

    memory_profiler

Check RAM usage and memory leaks.


====================================================
WHAT SHOULD I LEARN?
====================================================

Must Know:

    ✓ cProfile

Good To Know:

    ✓ memory profiling

Advanced:

    ✓ line_profiler

Most developers only use:

    cProfile

when performance issues appear.


====================================================
MOST IMPORTANT COMMANDS
====================================================

Run cProfile:

    python -m cProfile app.py

Install line_profiler:

    pip install line_profiler

Run line profiler:

    kernprof -l -v app.py

Install memory profiler:

    pip install memory-profiler

Run memory profiler:

    python -m memory_profiler app.py


====================================================
ONE-LINE MEMORY TRICK
====================================================

cProfile        → Which function is slow?

line_profiler   → Which line is slow?

memory_profiler → Which code uses the most RAM?

"""
"""
Senior Developer Reality

90% of the time:
    cProfile

When optimizing critical code:
    line_profiler

When memory usage becomes a problem:
    memory_profiler

"""