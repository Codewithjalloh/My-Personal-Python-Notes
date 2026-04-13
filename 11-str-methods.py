"""
String methods — Built-in operations on str objects: measure length, search, slice, change case,
strip whitespace, split, replace substrings, and more.
"""

# Assign a sample string to my_comment
my_comment = "This is my short comment"
# Print the whole string
print(my_comment)
# Print the number of characters in the string
print(len(my_comment))
# Count how many space characters appear in my_comment
print(my_comment.count(' '))
# Count how many times the substring 'is' appears
print(my_comment.count('is'))
# Print the character at index 4 (0-based indexing)
print(my_comment[4])
# Slice from index 2 up to (but not including) index -10 from the end
print(my_comment[2:-10])
# Slice characters at indices 3 through 6 inclusive start, exclusive end at 7
print(my_comment[3:7])
# Return index of first 'short' or -1 if missing
print(my_comment.find('short'))
# find returns -1 for 'long' since it is not in the string
print(my_comment.find('long'))
# Confirm find('long') equals -1
print(my_comment.find('long') == -1)
# Split on spaces into a list of words
print(my_comment.split(' '))
# Uppercase copy of the string
print(my_comment.upper())
# Lowercase copy
print(my_comment.lower())
# List names of all attributes and methods on the str instance
print(dir(my_comment))

# Replace first occurrence of 'short' with 'long' and reassign my_comment
my_comment = my_comment.replace('short', 'long')

# Print the updated string
print(my_comment)
