"""
Scope — Where a name is visible. Function locals hide globals with the same name; LEGB order
(local, enclosing, global, built-in) resolves names when you read them.
"""

# Module-level name c
c = True


def mult(a, b):
    # Local c shadows global c; holds product
    c = a * b
    print(dir())
    return c


print(mult(100, 30))
print(dir())
