"""
Booleans (bool) — Just True and False. They drive if conditions and logical combinations with
and, or, and not; many values can be treated as “truthy” or “falsy”.
"""

# Boolean flag set to False
db_is_available = False

# Print its value
print(db_is_available)
# Its type is bool
print(type(db_is_available))
# isinstance confirms bool
print(isinstance(db_is_available, bool))

# Reassign to True
db_is_available = True
print(db_is_available)


# Non-zero int is truthy
print(bool(10))  # True
# Zero is falsy
print(bool(0))  # False
# Zero float is falsy
print(bool(0.0))  # False
# Non-empty string is truthy
print(bool('abc'))  # True
# Empty string is falsy
print(bool(''))  # False


# Comparison produces bool
print(100 > 50)
print(100 == 50)
# Lists compared element-wise; these differ in length so False
print([1, 2, 3] == [1, 2, 3, 4])
# Equal lists
print([1, 2, 3] == [1, 2, 3])

is_available = True
# not flips the boolean
print(not is_available)

# Non-empty name string Noah
my_name = 'Noah'

# and requires both sides truthy; both are True here
print(is_available and my_name)

# Block runs only if condition is truthy
if is_available and my_name:
    print("Is available")
