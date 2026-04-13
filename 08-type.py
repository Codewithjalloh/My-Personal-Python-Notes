"""
type() — Returns the class of a value (e.g. int, str, list). You use it to inspect what kind
of data something is at runtime.
"""

# Assign 777 to my_num
my_num = 777
# True if the type of my_num is int (it is)
print(type(my_num) == int)  # True

# Print the type object for built-in int
print(type(int))
# Print the type object for built-in str
print(type(str))
# Print the type object for built-in bool
print(type(bool))
# Print the type object for built-in list
print(type(list))
# Print the type object for built-in dict
print(type(dict))
