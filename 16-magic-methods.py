# List names of attributes on the str type
print(dir(str))


# Print docstring for str and bool types
print(str.__doc__)
print(bool.__doc__)


# Two integers for comparison
my_num = 10
other_num = 20

# __eq__ is the method behind == ; 10 equals 20 is False
print(my_num.__eq__(other_num))
# Same as calling == 
print(my_num == other_num)

# help shows documentation for __add__ on the int instance
print(help(my_num.__add__))
