# Module-level name c
c = True


def mult(a, b):
    # Local c shadows global c; holds product
    c = a * b
    print(dir())
    return c


print(mult(100, 30))
print(dir())
