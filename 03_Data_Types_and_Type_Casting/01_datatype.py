# 1. Introduction to Data Types
# -> Data types are an important concept in programming that define the type of data a variable can hold.
# -> Python has several built-in data types, including:
#    - Integer (int) -> whole numbers, e.g., 1, 2, 3
#    - Float (float) -> decimal numbers, e.g., 3.14, 2.71
#    - String (str) -> sequences of characters, e.g., "Hello, World!"
#    - Boolean (bool) -> true or false values, e.g., True, False
#    - None (NoneType) -> represents the absence of a value
#    - List (list) -> ordered, mutable collections of items, e.g., [1, 2, 3]
#    - Tuple (tuple) -> ordered, immutable collections of items, e.g., (1, 2, 3)
#    - Dictionary (dict) -> unordered collections of key-value pairs, e.g., {"name": "Alice", "age": 30}
#    - Set (set) -> unordered collections of unique items, e.g., {1, 2, 3}


# 2. Checking Data Types (type())
# -> You can check the data type of a variable using the type() function.
x = 10
print("Data type of x:", type(x))   # Output: <class 'int'>

y = 3.14
print("Data type of y:", type(y))   # Output: <class 'float'>

z = "Hello, World!"
print("Data type of z:", type(z))   # Output: <class 'str'>

a = True
print("Data type of a:", type(a))   # Output: <class 'bool'>

b = None
print("Data type of b:", type(b))   # Output: <class 'NoneType'>

c =  [1, 2, 3, 4, 5]
print("Data type of c:", type(c))   # Output:  <class 'list'>

d =  {"name":"mufiz", "age":20}
print("Data type of d:", type(d))   # Output: <class 'dict'>

e = (1, 2, 3, 4, 5)
print("Data type of e:", type(e))   # Output: <class 'tuple'>

f = {1, 2, 3, 4, 5}
print("Data type of f:", type(f))   # Output: <class 'set'>


# 3. Mutable vs Immutable Data Types
# -> Mutable data types can be changed after they are created, while immutable data types cannot be changed.
# -> Examples of mutable data types: list, dict, set
# -> Examples of immutable data types: int, float, str, tuple

# Mutable Example:
numbers = [1, 2, 3]
numbers[0] = 10
print("Modified list:", numbers)  # Output: [10, 2, 3]

# Immutable Example:
name = "Mufiz"
# name[0] = "J"         # This would raise an error since strings are immutable
print("Name:", name)    # Output: Name: Mufiz
