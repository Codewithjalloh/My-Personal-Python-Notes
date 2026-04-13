"""
Recursion — A function that calls itself with simpler inputs until a base case stops the chain.
Useful for tree-like problems; watch stack depth and efficiency versus iteration.
"""

import math


def calc_factorial(num: int):
    # Guard: must be int
    if type(num) is not int:
        raise TypeError("Number must be integer")
    # Guard: factorial defined for positive ints; 0! is 1 but this raises for <=0 except 1 handled below
    if num <= 0:
        raise ValueError("Number must be positive")
    # Base case: 1! = 1
    if num == 1:
        return 1
    # Recursive step: n * (n-1)!
    return num * calc_factorial(num - 1)


print(calc_factorial(10))
# print(calc_factorial('abc'))  # TypeError: Number must be integer

# Library implementation (optimized C)
print(math.factorial(10))  # 10 * 9 * 8 ... 2 * 1
