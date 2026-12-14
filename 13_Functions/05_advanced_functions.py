# 1. Recursive Functions
# -> A recursive function calls itself.
# -> Every correct recursive solution needs a base case.
# -> The base case stops the recursive calls.
def countdown(number):
    if number == 0:          # Base case
        print("Done!")
        return

    print(number)
    countdown(number - 1)     # Recursive call

countdown(3)
# Output:
# 3
# 2
# 1
# Done!


# 2. Recursion Example: Factorial
# -> Factorial of 5 is 5 * 4 * 3 * 2 * 1.
# -> The factorial of 0 is 1.
def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)

print(factorial(5))
# Output:
# 120


# 3. Lambda Functions
# -> A lambda function is a small anonymous function.
# -> It can contain only one expression.
# -> The expression result is returned automatically.

# - Syntax:
# lambda parameters: expression

square = lambda number: number ** 2
print(square(5))
# Output:
# 25


# 4. Lambda with Multiple Arguments
add = lambda a, b: a + b
print(add(10, 20))
# Output:
# 30


# 5. Lambda with sorted()
# -> The key argument tells sorted() what value to use for sorting.
students = [
    {"name": "Amit", "marks": 75},
    {"name": "Mufiz", "marks": 85},
    {"name": "Rahul", "marks": 90}
]

result = sorted(students, key=lambda student: student["marks"])
print(result)
# Output:
# Students sorted by marks in ascending order.


# 6. Lambda with map()
# -> map() applies a function to every item in an iterable.
# -> In Python 3, map() returns an iterator.
numbers = [1, 2, 3, 4]
squares = list(map(lambda number: number ** 2, numbers))

print(squares)
# Output:
# [1, 4, 9, 16]


# 7. Lambda with filter()
# -> filter() keeps items for which the function returns True.
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

print(even_numbers)
# Output:
# [2, 4, 6]


# 8. Function Documentation (Docstrings)
# -> A docstring describes what a function does.
# -> It is written as the first statement inside a function.
# -> Triple quotes are commonly used for docstrings.
def calculate_area(length, width):
    """Return the area of a rectangle."""
    return length * width

print(calculate_area(5, 3))
print(calculate_area.__doc__)
# Output:
# 15
# Return the area of a rectangle.


# 9. Using help() -> help() displays documentation about a function or object.
help(calculate_area)


# 10. Important Points
# -> Recursion: a function calls itself.
# -> Base case: stops recursion.
# -> Lambda: a short anonymous function with one expression.
# -> map(): transforms each item.
# -> filter(): selects items based on a condition.
# -> sorted(): can use a lambda function through key.
# -> Docstring: documents the purpose of a function.
