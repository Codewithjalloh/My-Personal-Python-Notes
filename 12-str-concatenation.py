"""
String concatenation — Combining smaller strings into one using +, format(), or f-strings;
often you need str() to mix text with numbers.
"""

# 1. Plus operator
# Name string for concatenation demo
my_name = 'David'
# Hobby string
my_hobby = 'running'
# Hour as integer
time = 8

# Build a string by concatenating with +; str(time) converts int to str
info = my_name + ' likes ' + my_hobby + ' at ' + str(time) + " o'clock"
# Display the built string
print(info)


# 2. f-string
# Same variables with a different name example
my_name = 'James'
my_hobby = 'running'
time = 8

# f-string interpolates expressions inside { } directly
info = f"{my_name} likes {my_hobby} at {time} o'clock"
print(info)


# 3. format string method
my_name = 'Lilly'
my_hobby = 'running'
time = 8

# str.format fills {} placeholders in order
info = "{} likes {} at {} o'clock".format(my_name, my_hobby, time)
print(info)


# 4. string interpolation
# Old-style % formatting; %s expects string values from the tuple
info = "%s likes %s at %s o'clock" % (my_name, my_hobby, time)
print(info)
