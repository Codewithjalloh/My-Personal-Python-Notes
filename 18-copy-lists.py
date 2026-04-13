"""
Copying lists — Making a second list that starts equal but can change independently. Shallow copies
share inner mutable objects; deep copies (see also copy.deepcopy) duplicate nested structure.
"""

# Original list with mixed types
my_list = [10, 'abc', True]

# OPTION 1
# Slice [:] creates a shallow copy of the list
copy_of_my_list = my_list[:]

# # OPTION 2
# copy_of_my_list = my_list.copy()

# # OPTION 3
# copy_of_my_list = list(my_list)

# Append to the copy only
copy_of_my_list.append(100)
# Original unchanged
print(my_list)
print(copy_of_my_list)
# Different objects
print(id(my_list) == id(copy_of_my_list))
print(id(my_list))
print(id(copy_of_my_list))
