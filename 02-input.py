# Prompt the user with a message and store their typed response in my_name (always a string)
my_name = input("Please enter your name: ")

# Display whatever string the user entered
print(my_name)

# Prompt for another input and store it (still a string, even if user types digits)
my_favorite_num = input("Please enter your favorite number: ")

# Show the stored favorite number string
print(my_favorite_num)
# Show the runtime type of my_favorite_num (str, not int)
print(type(my_favorite_num))

# Call the string method upper() on my_name and print the result
print(my_name.upper())
