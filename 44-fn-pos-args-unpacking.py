"""
Unpacking in calls (*iterable) — Spreads a sequence into separate positional arguments when you
call a function, instead of indexing each element by hand.
"""


def calculate_rectangle_area(length: int, width: int):
    return length * width


dimensions = [100, 20]

# area = calculate_rectangle_area(dimensions[0], dimensions[1])
# print(area)

# * unpacks list items as separate positional arguments
area = calculate_rectangle_area(*dimensions)
print(area)
