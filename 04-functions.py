"""
Functions — Named, reusable pieces of code that take inputs (arguments/parameters) and can
return a value. They organize logic and avoid repeating the same code.
"""

# 1. function declaration
# Define hello: it accepts name and prints the name and two greeting lines
def hello(name):
    print(name)
    print("Hello, there!")
    print("Hi there")


# Call hello with the string James as the name argument
hello("James")
# Call hello with the string Alice
hello("Alice")


# 2. function parameters and arguments
# Define add_numbers: adds a and b and prints the sum
def add_numbers(a, b):
    sum = a + b
    print(sum)


# Call add_numbers with 5 and 2
add_numbers(5, 2)
# Call with larger integers
add_numbers(100, 50)
# Call with int and float (both numeric)
add_numbers(8, 10.5)


# 3. return statement
# multiply_numbers returns a*b; code after return does not run
def multiply_numbers(a, b):
    result = a * b
    return result
    print("This line is not executed!")


# Store the return value of multiply_numbers(20, 5) and print it
result_of_multiplication = multiply_numbers(20, 5)
print(result_of_multiplication)

# Print the return value directly without storing in a variable
print(multiply_numbers(15, 2))
