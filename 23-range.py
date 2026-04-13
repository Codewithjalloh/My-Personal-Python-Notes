"""
range — Represents a sequence of integers (start, stop, step) without storing them all in memory.
Common in for loops and when you need evenly spaced numbers.
"""

# 1. Ranges with start, stop and step
# Odd numbers from 1 up to but not including 100, step 2
odd_nums = range(1, 100, 2)
# Even numbers 0..100 inclusive at step 2 (stop exclusive so 101)
even_nums = range(0, 101, 2)

print(list(odd_nums))
print(list(even_nums))


# 2. Index and count methods of the ranges
odd_nums = range(1, 100, 2)

# Position of 51 in the sequence
print(odd_nums.index(51))
print(odd_nums.count(50))
print(odd_nums.count(51))

# range attributes
print(odd_nums.start)
print(odd_nums.stop)
print(odd_nums.step)


# 3. Range with start and stop
my_range = range(5, 8)

print(my_range.start)
print(my_range.stop)
print(my_range.step)


# 4. Conversion of the range to list, tuple or set
odd_nums = range(1, 100, 2)

print(list(odd_nums))
print(tuple(odd_nums))
print(set(odd_nums))
print(dict(odd_nums))  # TypeError
