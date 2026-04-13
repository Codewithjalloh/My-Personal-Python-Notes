"""
for with str, range, set — Characters of a string, numbers from range, or arbitrary order for set
elements (sets are unordered).
"""

# 1. Iteration of the string using "for in" loop
# Name to iterate character by character
name = 'Jennifer'

# Each loop assigns one character to char
for char in name:
    print(char)


# 2. Iteration of the range using "for in" loop
# range(7) yields 0 through 6
for i in range(7):
    print(i)


# 3. Iteration of the range with step using "for in" loop
# Count down from 10 to 0 inclusive (step -1)
for i in range(10, -1, -1):
    print(i)
print("Rocket launch!")


# 4. Iteration of the set using "for in" loop
# Set of genre strings (order is arbitrary)
genres = {'Romance', 'Fantasy', 'Mystery', 'Science Fiction'}

# Each element appears once; order not guaranteed
for genre in genres:
    print(f"My favorite genre is {genre}")
