"""
Strings (str) — Text data: characters inside quotes. You can escape special characters, join
literals across lines, or use triple quotes for multi-line strings.
"""

# Assign a normal string to long_str
long_str = "This is a very long string"

# Reassign using single quotes; backslash escapes the apostrophe inside the string
long_str = 'It\'s a great day today'

# Implicit line continuation: adjacent string literals are concatenated into one str
long_str = "This is a " \
           "very long " \
           "string"

# Triple-quoted string spans multiple lines; newlines are part of the string
long_str = """This is a very, very,
 very, very, very, very, very,
 very, very, very, very, very, very,
 very, very, very, very, very, very long string"""

# Print the final long_str
print(long_str)
# Print its type (str)
print(type(long_str))
# True: type equals str
print(type(long_str) == str)
# Print the id of the string object
print(id(long_str))
