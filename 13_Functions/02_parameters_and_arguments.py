# 1. Parameters and Arguments
# -> Parameters are variable names written in the function definition.
# -> Arguments are actual values passed when calling the function.

def greet(name):       # name is a parameter
    print("Hello", name)

greet("Mufiz")         # "Mufiz" is an argument
# Output:
# Hello Mufiz


# 2. Multiple Parameters
# -> A function can accept more than one parameter.
def student_info(name, age):
    print("Name:", name)
    print("Age:", age)

student_info("Mufiz", 20)
# Output:
# Name: Mufiz
# Age: 20


# 3. Positional Arguments
# -> Values are assigned to parameters according to their position.
# -> The order of arguments matters.
def subtract(a, b):
    print(a - b)

subtract(10, 4)
# Output:
# 6


# 4. Keyword Arguments
# -> Values are assigned using parameter names.
# -> The order of keyword arguments does not matter.
def student(name, age):
    print(name, age)

student(age=20, name="Mufiz")
# Output:
# Mufiz 20


# 5. Default Arguments
# -> A default value is used when an argument is not provided.
# -> Parameters with default values must come after required parameters.
def greet_user(name, message="Welcome"):
    print(message, name)

greet_user("Mufiz")
greet_user("Mufiz", "Good morning")
# Output:
# Welcome Mufiz
# Good morning Mufiz


# 6. Combining Positional and Keyword Arguments
# -> Positional arguments must come before keyword arguments in a call.
def profile(name, city):
    print(name, "lives in", city)

profile("Mufiz", city="Rajkot")
# Output:
# Mufiz lives in Rajkot


# 7. Important Points
# -> Parameter: variable in the function definition.
# -> Argument: value passed to the function.
# -> Positional arguments depend on order.
# -> Keyword arguments use parameter names.
# -> Default arguments provide fallback values.
# -> Do not give a non-default parameter after a default parameter.
