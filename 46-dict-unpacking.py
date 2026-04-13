"""
Dictionary unpacking in literals (**dict) — Merges one mapping into another dict expression,
letting you override keys or add new ones in one {...} literal.
"""

# 1. Adding keys or modifying values of the keys
person = {'name': 'John', 'age': 23}

# other_person = person.copy()
# other_person['age'] = 30

# Merge literals: spread person then override age and add occupation
other_person = {
    **person,
    'age': 30,
    'occupation': 'teacher'
}

print(person)
print(other_person)
print(id(person) == id(other_person))


# 2. Merging two dictionaries
default_settings = {'theme': 'light', 'font_size': 16}
user_settings = {'font_size': 20, 'show_avatar': True}

# merged_settings = {
#     **default_settings,
#     **user_settings
# }

merged_settings = default_settings | user_settings

print(merged_settings)
