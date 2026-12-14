# 1. Loops with Data Structures
# -> A loop allows us to access and process elements one by one.
# -> We commonly use for loops with lists, tuples, sets, dictionaries, and strings.
# -> We can also combine loops with conditions to filter specific elements.


# 1.1 for Loop with Lists
# -> A list stores multiple elements.
# -> A for loop accesses each element one by one.
numbers = [10, 20, 30, 40]

for num in numbers:
    print(num)
# Output:
# 10
# 20
# 30
# 40


# 1.2 for Loop with Tuples
# -> A tuple is similar to a list, but its elements cannot be changed.
# -> A for loop accesses each tuple element one by one.
languages = ("Python", "Java", "C++")

for language in languages:
    print(language)
# Output:
# Python
# Java
# C++


# 1.3 for Loop with Sets
# -> A set stores unique elements.
# -> A for loop accesses each element.
# -> Set elements do not have a guaranteed order.
numbers = {10, 20, 30}

for num in numbers:
    print(num)              # Output: 10, 20, 30 (order may vary)


# 1.4 for Loop with Dictionaries
# -> A dictionary stores data in key-value pairs.
# -> We can use keys(), values(), and items() to access dictionary data.
student = {
    "name": "Mufiz",
    "age": 20,
    "marks": 85
}

# - Accessing Keys
for key in student.keys():
    print(key)
# Output:
# name
# age
# marks

# - Accessing Values
for value in student.values():
    print(value)
# Output:
# Mufiz
# 20
# 85

# - Accessing Keys and Values Together
for key, value in student.items():
    print(key, value)
# Output:
# name Mufiz
# age 20
# marks 85


# 1.5 for Loop with Strings
# -> A string is a sequence of characters.
# -> A for loop accesses each character one by one.
name = "Python"

for char in name:
    print(char)
# Output:
# P
# y
# t
# h
# o
# n


# 1.6 Looping with Conditions
# -> We can combine loops with if statements.
# -> This allows us to filter elements based on a condition.
numbers = [10, 15, 20, 25, 30]

for num in numbers:
    if num % 2 == 0:
        print(num)
# Output:
# 10
# 20
# 30


# 1.7 Nested Loops
# -> A nested loop means placing one loop inside another loop.
# -> The outer loop runs first.
# -> For every outer loop iteration, the inner loop completes all its iterations.
# -> Nested loops are useful for tables, patterns, and multidimensional data.
for i in range(1, 3):
    for j in range(1, 3):
        print(i, j)
# Output:
# 1 1
# 1 2
# 2 1
# 2 2


# 1.8 Practical Example: Filtering Dictionary Data
# -> In Data Science, we often filter records based on conditions.
# -> Here, we select students who scored 80 or more marks.

students = [
    {"name": "Amit", "marks": 75},
    {"name": "Mufiz", "marks": 85},
    {"name": "Rahul", "marks": 90}
]

for student in students:
    if student["marks"] >= 80:
        print(student["name"])

# Output:
# Mufiz
# Rahul
