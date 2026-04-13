"""
Dictionaries (dict) — Key–value maps in curly braces. Look up by key, add or change entries,
iterate keys/values/items; keys must be hashable (immutable-ish).
"""

# 1. Working with keys and values in the dictionary
# Dict with bike brand and price
my_bike = {'brand': 'Custom', 'price': 2000}

# Access value by key brand
print(my_bike['brand'])
# Add new key color
my_bike['color'] = 'red'
print(my_bike)


# 2. Changing value of specific key
my_bike = {'brand': 'Custom', 'price': 2000}

print(my_bike)
# Update price
my_bike['price'] = 3000
print(my_bike)


# 3. Getting all keys from the dictionary
my_bike = {'brand': 'Custom', 'price': 2000}

# keys() view converted to list
keys = list(my_bike.keys())
print(type(keys))
print(keys)


# 4. Getting pairs of keys and values from the dictionary
my_bike = {'brand': 'Custom', 'price': 2000}

# items() yields (key, value) pairs
print(my_bike.items())


# 5. Copying the dictionary
my_bike = {'brand': 'Custom', 'price': 2000}

# Shallow copy
other_bike = my_bike.copy()

# Mutate copy only
other_bike['color'] = 'red'
print(my_bike)
print(other_bike)


# 6. "get" method vs square brackets notation for accessing key values
my_bike = {'brand': 'Custom', 'price': 2000}

# get with default if key missing
print(my_bike.get('color', 'black'))
# Brackets require existing key or KeyError
print(my_bike['brand'])


# Build dict from list of pairs
my_list = [('a', 10), ('b', 20)]

print(dict(my_list))
