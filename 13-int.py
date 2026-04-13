"""
Integers (int) — Whole numbers for counting, indexing, and integer math. Literals may use
underscores (1_000) for readability; some operations promote to float.
"""

# Assign two integers
my_num = 1000
other_num = 100

# Add them and store in res
res = my_num + other_num
# Print the sum (1100)
print(res)


# Underscores in numeric literals are ignored (readability for large numbers)
my_num = 1_000_000_000_000
other_num = 1_000

# True division always returns float in Python 3
res = my_num / other_num
print(res)


# Read user input as a string
input_str = input("Enter any number: ")
# Show that input is always str
print(type(input_str))
# Try converting to int; may raise ValueError
try:
    input_num = int(input_str)
    print(type(input_num))
except ValueError:
    print("Not able to convert to int")
