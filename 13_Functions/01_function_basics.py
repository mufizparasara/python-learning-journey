# 1. Introduction to Functions
# -> A function is a reusable block of code that performs a specific task.
# -> Functions help us avoid repeating the same code.
# -> Python has built-in functions and user-defined functions.

# - Built-in functions
# -> These functions are already available in Python.
print("Hello, Python!")
print(len("Python"))
print(max(10, 20, 30))


# 2. Defining a Function
# -> Use the def keyword to create a function.
# -> The function body must be indented.

# - Syntax:
# def function_name():
#     statements

def greet():
    print("Hello!")
    print("Welcome to Python.")
# -> Defining a function does not execute its code.
# -> The function runs when we call it.


# 3. Calling a Function
# -> To execute a function, write its name followed by parentheses.

greet()
# Output:
# Hello!
# Welcome to Python.


# 4. Function with a Simple Task
# -> A function can contain multiple statements.
def show_message():
    print("Learning Python")
    print("Practicing functions")

show_message()
# Output:
# Learning Python
# Practicing functions


# 5. Why Use Functions?
# -> Reusability: write code once and use it many times.
# -> Organization: divide a program into smaller parts.
# -> Maintenance: update code in one place.
# -> Readability: give meaningful names to tasks.
def calculate_total():
    price = 100
    quantity = 3
    print(price * quantity)

calculate_total()
# Output:
# 300
