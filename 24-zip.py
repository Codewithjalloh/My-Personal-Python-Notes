"""
zip — Takes several iterables and pairs elements by index into tuples; stops when the shortest
one ends. Useful to loop over related lists in parallel.
"""

# 1. Zip object creation and its conversion to a list
products = ['phone', 'tablet', 'laptop']
quantities = [343, 13, 74]

# zip pairs elements by position; returns iterator
products_qtys = zip(products, quantities)

print(products_qtys)
print(type(products_qtys))

# Materialize into list of tuples (consumes iterator)
products_qtys_list = list(products_qtys)
print(products_qtys_list)


# 2. Iteration over the zip object
products = ['phone', 'tablet', 'laptop']
quantities = (343, 13, 74)
tags = 'asd'

# zip stops at shortest iterable (3 pairs here)
products_qtys = zip(products, quantities, tags)

for product in products_qtys:
    print(product)
    print(product[0])


# 3. Conversion of the zip object to a dictionary
products = ['phone', 'tablet', 'laptop']
quantities = (343, 13)

products_qtys = zip(products, quantities)

# dict needs pairs; zip yields (key, value) pairs
products_qtys_dict = dict(products_qtys)
print(products_qtys_dict)
