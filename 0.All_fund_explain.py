"""
0. All fundamentals — plain-English cheat sheet (read the comments below).

Topics: what Python is, why use it, variables, full fundamentals overview,
what you can build, famous packages, useful links, and learning tips.

This file is notes, not a program you must run. Scroll through or print it.
"""

# =============================================================================
# WHAT IS PYTHON?
# =============================================================================
# Python is a programming language: a way to write instructions for a computer
# using words and symbols that look a bit like English. A program called the
# "Python interpreter" reads your code line by line and does what you asked.
#
# People call Python "high-level" because you describe *what* you want (e.g.
# "sort this list") without managing every tiny detail of the machine. It is
# widely used for websites, data science, automation, games, tools, and AI.

# =============================================================================
# WHY DO WE USE PYTHON?
# =============================================================================
# - Readable: code is often clear to beginners and teammates.
# - Versatile: one language for scripts, web backends, data, and more.
# - Large community: lots of free tutorials, libraries, and answers online.
# - Batteries included: many useful tools ship with Python (files, dates, etc.).
# - Libraries: you can add packages for almost any task (after you learn basics).
#
# Trade-off: for some jobs (e.g. extreme low-level speed) other languages win,
# but Python is an excellent first language and stays useful for years.

# =============================================================================
# WHAT IS A VARIABLE?
# =============================================================================
# A variable is a *name* you give to a value stored in memory. You pick the name;
# Python remembers the value so you can use it later without retyping it.
#
# Think of a variable like a label on a box: the label is the name, the box
# holds the value. You can change what is in the box (reassign the variable).

# Examples (uncomment to run):
# age = 25              # name "age" points to the integer 25
# user_name = "Alex"    # name "user_name" points to a string
# total = age + 5       # you can compute new values using old names
#
# Rules of thumb:
# - Use letters, digits, underscore; do not start with a digit.
# - Use descriptive names: user_count is clearer than x.
# - Python is case-sensitive: Name and name are different variables.

# =============================================================================
# PYTHON FUNDAMENTALS — FULL OVERVIEW (basic terms)
# =============================================================================
# Use this as a checklist. Your numbered lesson files (01-, 02-, …) match these
# ideas in more detail with runnable examples.
#
# --- Program basics ---
# - Script: a .py file the interpreter runs from top to bottom.
# - Comments: lines starting with # (or triple-quoted strings for docstrings).
# - Indentation: spaces that group code into blocks (if, loops, functions).
#   Wrong indentation is a SyntaxError or changes meaning — use 4 spaces per level.
#
# --- Built-in types (values Python knows out of the box) ---
# - int: whole numbers (e.g. 42, -3).
# - float: decimals (e.g. 3.14); watch rounding in money — use Decimal if needed.
# - str: text in quotes; immutable (methods return new strings).
# - bool: True or False; used in conditions and with and / or / not.
# - None: special value meaning “no value” / “missing”.
# - list: ordered, mutable sequence [1, "a", True]; use [] and indexing.
# - tuple: ordered, immutable sequence (1, "a"); good for fixed pairs.
# - dict: key → value map {"name": "Alex"}; fast lookup by key.
# - set: unordered unique items {1, 2, 3}; good for membership tests.
#
# --- Inspecting values ---
# - type(x): what kind of value x is.
# - isinstance(x, SomeType): safe check for types (preferred in many APIs).
# - id(x): identity of the object in memory (advanced; see 07-id.py).
#
# --- Operators ---
# - Math: + - * / // % ** (floor division //, remainder %, power **).
# - Compare: == != < <= > >=; chains like 0 < x < 10 are allowed.
# - Logic: and, or, not (short-circuit: stop as soon as result is known).
# - Membership: in, not in (for strings, lists, dict keys, sets).
#
# --- Strings ---
# - Quotes: 'single', "double", """multiline"""; escape with \ if needed.
# - f-strings: f"Hello {name}" for readable formatting.
# - Slicing: s[start:stop:step]; indices can be negative (from the end).
# - Common methods: .lower(), .upper(), .strip(), .split(), .replace(), etc.
#
# --- Input and output ---
# - print(...): show values on the screen; sep= and end= optional.
# - input("prompt"): always returns a str; convert with int(), float(), etc.
#
# --- Control flow ---
# - if / elif / else: run one branch when a condition is true.
# - Ternary: x if condition else y (compact if/else in an expression).
# - for x in iterable: repeat for each item (list, string, range, dict keys, …).
# - while condition: repeat while condition stays true.
# - break: exit the nearest loop; continue: skip to next iteration.
# - range(start, stop, step): numbers for counting loops (stop is exclusive).
#
# --- Functions ---
# - def name(parameters): define reusable blocks; return sends a value back.
# - Positional vs keyword arguments: order vs name=value.
# - Default parameters: def f(a, b=1): optional b.
# - *args: extra positional arguments collected into a tuple.
# - **kwargs: extra keyword arguments collected into a dict.
# - Scope: names “inside” a function are local unless you use global (sparingly).
# - Docstrings: """text""" right under def — documents the function.
# - lambda: tiny anonymous functions (often with sorted, filter, map).
#
# --- Errors and debugging ---
# - Exception: when something goes wrong at runtime (ValueError, TypeError, …).
# - try / except: catch and handle errors; else runs if no error; finally always runs.
# - raise: create your own error when rules are broken.
# - Read tracebacks from the bottom: last line is the error type and message.
#
# --- Files and data on disk ---
# - open(path, mode): 'r' read, 'w' write, 'a' append; prefer with open(...) as f.
# - pathlib.Path: modern paths (join with /, .read_text(), .write_text()).
# - json, csv modules: exchange data with other programs (see your lessons).
#
# --- Modules and packages ---
# - import module / from module import name: reuse code split across files.
# - pip: installs third-party packages from PyPI; import after install.
# - if __name__ == "__main__": pattern so a file can be run or imported safely.
#
# --- Object-oriented programming (OOP) ---
# - class: blueprint for objects with attributes (data) and methods (functions).
# - __init__(self, ...): constructor; self is the instance being built.
# - Inheritance: class Child(Parent): extend or override behavior.
# - Encapsulation / abstraction: hide details; abstract base classes for contracts.
#
# --- Intermediate ideas (after the above feels easy) ---
# - List/dict/set comprehensions: compact loops that build collections.
# - Generators: lazy sequences (memory-friendly); yield in functions.
# - Decorators: functions that wrap other functions (@name syntax).
# - copy vs deepcopy: shallow copy shares nested mutables; deepcopy duplicates all.
# - Regular expressions (re module): pattern matching in text.
#
# --- Style ---
# - PEP 8: naming (snake_case for functions/variables), line length, imports.
# - “Pythonic” code: simple, readable, use built-ins and standard library first.

# =============================================================================
# USEFUL WEBSITES AND LINKS (bookmark these)
# =============================================================================
# Official Python (downloads, docs, tutorial):
#   https://www.python.org/
#   https://docs.python.org/3/tutorial/
#
# Python documentation (look up any built-in function or type):
#   https://docs.python.org/3/
#
# PEP 8 — style guide (how to format code nicely, optional early on):
#   https://peps.python.org/pep-0008/
#
# Practice / courses (pick one style you like):
#   https://www.w3schools.com/python/
#   https://realpython.com/
#   https://automatetheboringstuff.com/  (free book, practical projects)

# =============================================================================
# WHAT CAN YOU DO WITH PYTHON? (real-world uses)
# =============================================================================
# Python is a general-purpose language: the same basics you learn apply to many
# domains. You usually add *packages* (libraries) for specialized work.
#
# Websites and web APIs
# - Backends: servers that talk to databases, handle logins, return JSON or HTML.
# - Frameworks help you structure that code (see famous packages below).
#
# Games
# - 2D games and prototypes (e.g. with Pygame); learning loops, graphics, input.
# - Big commercial games often use other engines, but Python is great to start.
#
# AI, machine learning, and data
# - Train models, work with tables of data, plot graphs, process images/text.
# - Research and industry both use Python heavily here.
#
# Automation and scripting
# - Rename files, scrape websites, send emails, schedule tasks, glue tools together.
#
# Data science and visualization
# - Clean data, statistics, charts for reports and dashboards.
#
# DevOps and cloud
# - Scripts for servers, deployment, testing, small tools for developers.
#
# Desktop apps (less common for beginners)
# - Simple GUIs with tkinter (built-in) or other toolkits.
#
# Science and engineering
# - Simulations, signal processing, labs — often with NumPy/SciPy ecosystem.

# =============================================================================
# FAMOUS PACKAGES (what they are for — install with pip when you need them)
# =============================================================================
# Install pattern in terminal:  pip install package_name
# Official package index (browse and read descriptions):
#   https://pypi.org/
#
# Web
# - Django       Full-featured web framework (sites, admin, ORM). https://www.djangoproject.com/
# - Flask        Lightweight web framework, flexible. https://flask.palletsprojects.com/
# - FastAPI      Modern APIs, automatic docs, async. https://fastapi.tiangolo.com/
#
# Games
# - pygame       2D games, graphics, sound. https://www.pygame.org/
#
# Data & AI / machine learning
# - numpy        Fast arrays and math on large data. https://numpy.org/
# - pandas       Tables (like spreadsheets) in code. https://pandas.pydata.org/
# - matplotlib   Plots and charts. https://matplotlib.org/
# - scikit-learn Classical ML (classification, regression, clustering). https://scikit-learn.org/
# - tensorflow   Deep learning (Google ecosystem). https://www.tensorflow.org/
# - pytorch      Deep learning (research and production). https://pytorch.org/
# - scipy        Extra science/math on top of NumPy. https://scipy.org/
#
# Requests & the web as a user
# - requests     Simple HTTP: download pages, call REST APIs. https://requests.readthedocs.io/
# - beautifulsoup4  Parse HTML (often with requests). https://www.crummy.com/software/BeautifulSoup/
#
# Testing & code quality
# - pytest       Running and writing tests. https://pytest.org/
#
# You do not need these on day one. Learn variables, functions, and files first;
# then pick *one* package that matches a project you care about.

# =============================================================================
# TIPS TO LEARN PYTHON FASTER (that actually work)
# =============================================================================
# 1. Type code yourself — do not only watch videos. Muscle memory matters.
# 2. Run small examples daily (15–30 minutes) instead of rare long cram sessions.
# 3. When something breaks, read the error message; it usually names the line.
# 4. Change one thing at a time in example code to see what happens.
# 5. After a lesson, write the same idea in your own words in a tiny script.
# 6. Use your numbered lesson files (01-, 02-, …) in order; they build on each other.
# 7. When stuck, search: "python 3" + your error text or goal — prefer official docs.
# 8. Learn debugging early: print() values, read traceback from bottom upward.

# End of notes.
