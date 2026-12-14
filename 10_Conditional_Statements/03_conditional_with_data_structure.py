# Conditional Statements with Data Structures



# 1. Conditions with Lists
# -> Use conditions to search and filter list elements.
# -> Combine for loops and if statements to process list data.

# -> Checking an element
numbers = [10, 20, 30, 40]
if 20 in numbers:
    print("Found")              # Output: Found

# -> Filtering even numbers
numbers = [10, 15, 20, 25, 30]
for num in numbers:
    if num % 2 == 0:
        print(num)
# Output:
# 10
# 20
# 30

# -> Using list comprehension
even = [n for n in numbers if n % 2 == 0]
print(even)                     # Output: [10, 20, 30]



# 2. Conditions with Tuples
# -> Use conditions to search and filter tuple elements.
# -> Tuples are immutable, so filtering creates a new tuple.

# -> Checking an element
languages = ("Python", "Java", "C++")
if "Python" in languages:
    print("Found")              # Output: Found

# -> Filtering numbers
numbers = (10, 15, 20, 25, 30)
even = tuple(n for n in numbers if n % 2 == 0)
print(even)                     # Output: (10, 20, 30)



# 3. Conditions with Sets
# -> Use conditions to search and filter unique elements.
# -> Sets automatically remove duplicate values.

# -> Checking an element
numbers = {10, 20, 30, 40}
if 20 in numbers:
    print("Found")              # Output: Found

# -> Filtering even numbers
numbers = {10, 15, 20, 25, 30}
even = {n for n in numbers if n % 2 == 0}
print(even)                     # Output: {10, 20, 30}

# -> Checking common elements
a = {10, 20, 30}
b = {20, 30, 40}
if a & b:
    print("Common elements found")  # Output: Common elements found



# 4. Conditions with Dictionaries
# -> Use conditions to check keys and filter key-value pairs.
# -> Use items() to access keys and values together.

# -> Checking a key
student = {"name": "Mufiz", "marks": 85}
if "name" in student:
    print(student["name"])      # Output: Mufiz

# -> Checking a value
if student["marks"] >= 40:
    print("Passed")             # Output: Passed

# -> Filtering dictionary values
students = {"Mufiz": 85, "Rahul": 35, "Amit": 90}
for name, marks in students.items():
    if marks >= 40:
        print(name)
# Output:
# Mufiz
# Amit

# -> Using dictionary comprehension
passed = {name: marks for name, marks in students.items() if marks >= 40}
print(passed)                   # Output: {'Mufiz': 85, 'Amit': 90}



# 5. Conditions with Nested Data Structures
# -> Nested data structures contain other data structures.
# -> Use conditions to access and filter nested data.
# -> Commonly used when working with JSON and API data.

# -> Filtering nested dictionary data
students = {
    "student1": {"name": "Mufiz", "marks": 85},
    "student2": {"name": "Rahul", "marks": 35}
}
for student in students.values():
    if student["marks"] >= 40:
        print(student["name"])
# Output:
# Mufiz

# -> Filtering products by price
products = [
    {"name": "Laptop", "price": 50000},
    {"name": "Mouse", "price": 500}
]
for product in products:
    if product["price"] <= 2000:
        print(product["name"])
# Output:
# Mouse



# 6. Important Points to Remember
# -> Lists: Use conditions to search and filter elements.
# -> Tuples: Filter elements to create a new tuple.
# -> Sets: Filter unique elements using set comprehension.
# -> Dictionaries: Use conditions to filter keys and values.
# -> Nested structures: Use conditions to extract specific data.
