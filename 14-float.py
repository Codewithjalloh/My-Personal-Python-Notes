"""
Floats (float) — Numbers with a fractional part. Handy helpers include rounding, checking whether the float represents a whole number, and converting to/from int.
"""

# A float representing a rating
average_rating = 4.65

# False: fractional part means not an integer mathematically as float
print(average_rating.is_integer())  # False
# Round to nearest int (5)
print(round(average_rating))  # 5
# Truncate toward zero to int (4)
print(int(average_rating))  # 4
# Convert int 100 to float 100.0
print(float(100))  # 100.0
