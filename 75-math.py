"""
math — Floating-point math helpers and constants: sqrt, trig, log, factorial, gcd, pi, e, etc.
"""

import math

# Euler’s number and pi constants
print(math.e)
print(math.pi)

# Square root of 225 and of a non-perfect square
print(math.sqrt(225))
print(math.sqrt(230.5))

# Factorial product 1×2×…×10
print(math.factorial(10))  # 1 * 2 * 3 * ... * 10

# Base-10 logarithm
print(math.log10(100))
print(math.log10(1000))
# Base-2 logarithm
print(math.log2(8))

# Floor rounds down; built-in round uses bankers’ rounding in some cases
print(math.floor(10.7))
print(round(10.7))
