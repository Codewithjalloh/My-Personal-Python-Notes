"""
Tuples — Ordered, immutable sequences, often written with parentheses. Good for fixed “records”
and for dict keys when you need an immutable container.
"""

# Tuple of two integers (width, height)
screen_res = (1920, 1080)

print(screen_res)
print(type(screen_res))
print(isinstance(screen_res, tuple))
print(id(screen_res))

# count how many times 1080 appears
print(screen_res.count(1080))
# index of first 1080
print(screen_res.index(1080))

# Tuple to mutable list, change first element, back to tuple
screen_res_list = list(screen_res)
screen_res_list[0] = 1444
print(screen_res_list)

screen_res = tuple(screen_res_list)
print(screen_res)
print(id(screen_res))


# New tuples for concatenation
screen_res = (1920, 1080)
screen_info = (True, 'Samsung', 150)

# + concatenates tuples into a new one
screen_data = screen_res + screen_info
print(screen_data)
print(screen_res)
print(screen_info)

# Indexing and length
print(screen_data[0])
print(screen_data[-1])
print(len(screen_data))
