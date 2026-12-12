# 1. What is User Input?
# -> User input is the data or information that a user provides to a program while it is running.
# -> In Python, you can get user input using the input() function, which reads a line of text from the user and returns it as a string.


# 2. Getting User Input
# -> You can use the input() function to prompt the user for input.
# -> The input() function takes an optional string argument that is displayed as a prompt to the user.
name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello,", name,"! You are", age, "years old.")


# 3. Converting User Input to Other Data Types
# -> By default, the input() function returns user input as a string.
# -> If you want to convert the input to another data type (like int or float), you can use type casting functions.

# Example 1: Converting user input to int
age = int(input("Enter your age: "))
print("You are", age, "years old.")

# Example 2: Converting user input to float
height = float(input("Enter your height in meters: "))
print("Your height is", height, "meters.")


# 5. Formatting User Input
# -> You can format user input using string formatting techniques to display it in a more readable way
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello, {name}! You are {age} years old.")


# 6. f-Strings (Formatted String Literals)
# -> f-strings are a way to embed expressions inside string literals, using curly braces {}.
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Using f-strings to format the output
print(f"Hello, {name}! You are {age} years old.")
