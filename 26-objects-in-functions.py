"""
Objects in functions — Arguments are passed by assignment: mutable objects (lists, dicts) can be
changed inside a function and the caller sees those changes unless you copy first.
"""

# 1. Mutation of the external list in the function
# Function pops last fruit and prints remaining with person name
def print_fruits_info(person_name, fruits):
    print(id(fruits))
    fruits.pop()
    for fruit in fruits:
        print(f'{person_name} likes {fruit}')


# Ethan’s name and a list of fruits (same list object passed in)
my_name = 'Ethan'
favorite_fruits = ['oranges', 'apples', 'bananas']

print_fruits_info(my_name, favorite_fruits)
print(id(favorite_fruits))
print(favorite_fruits)


# 2. Immutable objects as function arguments
def print_fruits_info(person_name, fruits):
    # Rebinds local name person_name to 'Alice'; outer my_name unchanged
    person_name = 'Alice'
    print(id(person_name))
    fruits.pop()
    for fruit in fruits:
        print(f'{person_name} likes {fruit}')


my_name = 'Lucas'
favorite_fruits = ['oranges', 'apples', 'bananas']

print_fruits_info(my_name, favorite_fruits)
print(id(my_name))
print(my_name)


# 3. Making a copy of the mutable object in the function
def print_fruits_info(person_name, fruits):
    # Work on a copy so original list is not popped
    fruits_copy = fruits.copy()
    fruits_copy.pop()
    for fruit in fruits_copy:
        print(f'{person_name} likes {fruit}')


my_name = 'Ava'
favorite_fruits = ['oranges', 'apples', 'bananas']

print_fruits_info(my_name, favorite_fruits)
print(favorite_fruits)
