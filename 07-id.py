"""
id() — Returns an integer identity for an object (often related to its memory address). Comparing
ids helps you see whether two variables refer to the exact same object.
"""

# Bind the name my_name to the string Oliver
my_name = 'Oliver'
# Print the unique id (memory address concept) of the object my_name refers to
print(id(my_name))

# Assign the integer 777 to my_num
my_num = 777

# other_num references the same int object as my_num (small ints may be cached)
other_num = my_num
# Print whether both names refer to the same object (True for same small int)
print(id(my_num) == id(other_num))
