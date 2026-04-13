"""
Lists — Ordered, mutable sequences in square brackets. You can index, slice, append, extend,
insert, remove, sort, and nest them.
"""

# Create a list of integers
my_nums = [10, 3, 100, 35]

# Print the list
print(my_nums)
# Length of the list
print(len(my_nums))
# Remove and return item at index 2 (the 100)
my_nums.pop(2)
print(my_nums)
# New length after pop
print(len(my_nums))


# Fresh list for extend demo
my_nums = [10, 3, 100, 35]

# Append all items from another iterable
my_nums.extend([34, 62])
print(my_nums)


# List with duplicate values
my_nums = [10, 3, 100, 35, 100]
# Index of first 100
print(my_nums.index(100))


# Another list
my_nums = [10, 3, 100, 35, 100]

# Remove all items
my_nums.clear()
print(my_nums)
# Append single item 50
my_nums.append(50)
print(my_nums)


# Concatenation demo
my_nums = [10, 3, 100, 35, 100]
other_nums = [351, 245, 425]

# + creates new list combining both
merged_nums = my_nums + other_nums
# merged_nums = my_nums.__add__(other_nums)
print(merged_nums)
# Original lists unchanged
print(my_nums)
print(other_nums)


# Mutate by index
my_nums = [10, 3, 100, 35, 100]

# Replace element at index 2 with 0
my_nums[2] = 0
print(my_nums)


# List mixing types including nested list and dict with name Charlotte
my_list = [True, None, 'abc', 10, 10.5, [1, 2], {'name': 'Charlotte'}]
print(my_list)
