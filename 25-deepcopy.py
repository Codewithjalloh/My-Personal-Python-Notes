"""
deepcopy — From the copy module: duplicates nested structures so inner lists and dicts are new
objects, not shared references (unlike a shallow copy).
"""

# Import deepcopy for recursive copying of nested mutable objects
from copy import deepcopy

# Nested dict with a list that must be copied deeply
info = {
    'name': 'Mia',
    'is_instructor': True,
    'reviews': []
}

# Independent copy; nested lists are also copied
info_deepcopy = deepcopy(info)
print(info_deepcopy)
print(id(info_deepcopy), id(info))

# Appending to reviews in each copy affects different lists
info_deepcopy['reviews'].append('Great course!')
info['reviews'].append('Thanks!')
print(id(info['reviews']), id(info_deepcopy['reviews']))

print(info)
print(info_deepcopy)
