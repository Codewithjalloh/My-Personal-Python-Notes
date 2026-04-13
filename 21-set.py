"""
Sets — Unordered collections of unique, hashable items. Fast membership tests; duplicates are
ignored; no indexing—use for unions, differences, and uniqueness.
"""

# Sets keep unique elements; duplicates are dropped
my_set = {10, 5, 5, 100, 10, 20}

print(my_set)
print(type(my_set))
print(isinstance(my_set, set))
print(len(my_set))

# my_set[0]  # TypeError: 'set' object is not subscriptable

# List allows indexing via __getitem__
my_list = [10, 5, 5, 100, 10, 20]

print(my_list.__getitem__(3))

# String indexing returns one character
my_str = 'asdfasdfads'
print(my_str.__getitem__(6))


# Empty set must be set(), not {} (that is dict)
my_set = set()
print(my_set)
print(type(my_set))


# Lists are unhashable and cannot be in a set — this line raises TypeError
my_set = {10, True, 'abc', [1, 2]}  # Error
