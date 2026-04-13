"""
isinstance() — Checks whether a value belongs to a type (or subclass). Usually clearer and safer
than writing type(x) is SomeClass when you care about interfaces and inheritance.
"""

# True: 777 is an instance of int
print(isinstance(777, int))
# True: all ints are instances of object (everything inherits from object)
print(isinstance(777, object))
# True: Sophia is a str
print(isinstance('Sophia', str))
# True: every str is an object
print(isinstance('Sophia', object))
# Show that object’s type is the metaclass type
print(type(object))  # <class 'type'>
