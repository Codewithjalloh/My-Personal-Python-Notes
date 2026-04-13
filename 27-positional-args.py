"""
Positional arguments — Values in a call are matched to parameters left-to-right by order. The count
and order must line up with the function definition (unless defaults or *args help).
"""

# 1. Matching quantity of the arguments and parameters
def my_fn(first, second):
    print(first)
    print(second)


# Two arguments for two parameters
my_fn(None, 10)


# 2. Arguments and parameters quantities mismatch
def my_fn(first, second):
    print(first)
    print(second)


# my_fn(None)  # Error — missing second argument


# 3. Default value for the parameter makes it optional
def my_fn(first, second=True):
    print(first)
    print(second)


# second defaults to True
my_fn(None)
