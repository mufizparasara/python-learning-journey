# 1. What is Tuple ?
# -> Structure in Python that allows you to store and manage a collection of items. Tuples are a built-in data
# -> They are ordered, immutable, and can hold elements of different data types.
# -> Tuples are defined using parentheses () and can contain elements such as numbers, strings, or even other tuples.
# -> Tuples allow duplicate values and are useful when you want to store data that should not be changed after creation.
# -> They are generally faster and more memory-efficient than lists for storing fixed collections of data.


# 2. Create Tuples
# -> You can create a tuple by enclosing elements in parentheses, separated by commas.
# -> You can also create an empty tuple or a tuple with a single element.
# -> A single-element tuple must contain a comma after the element.

# - Creating an empty tuple
my_tuple = ()

# - Creating a tuple with elements
my_tuple = (1, 2, 3, 4, 5)

# - Creating a tuple with mixed data types
mixed_tuple = (1, "Hello", 3.14, True)

# - Creating a tuple with duplicate values
duplicate_tuple = (1, 2, 2, 3, 3)

# - Creating a single-element tuple
single_tuple = (10,)

# - Creating a tuple without parentheses
my_tuple = 1, 2, 3, 4, 5


# 3. Accessing Tuple Elements
# -> You can access individual elements in a tuple using their index, which starts at 0 for the first element.
# -> You can also use negative indexing to access elements from the end of the tuple.
my_tuple = (10, 20, 30, 40, 50)

# - Accessing the first element
print(my_tuple[0])  # Output: 10

# - Accessing the last element
print(my_tuple[-1])  # Output: 50

# - Accessing the third element
print(my_tuple[2])  # Output: 30


# 4. Tuple Slicing
# -> Slicing allows you to access a specific portion of a tuple.
# -> The slicing syntax is tuple[start\:end\:step].
# -> The end index is excluded from the result.
my_tuple = (10, 20, 30, 40, 50)

# - Accessing elements from index 1 to 3
print(my_tuple[1:4])  # Output: (20, 30, 40)

# - Accessing the first three elements
print(my_tuple[:3])  # Output: (10, 20, 30)

# - Accessing the last three elements
print(my_tuple[-3:])  # Output: (30, 40, 50)

# - Accessing elements with a step
print(my_tuple[::2])  # Output: (10, 30, 50)


# 5. Immutability of Tuples
# -> Tuples are immutable, which means you cannot modify, add, or remove elements after creation.
# -> Attempting to change an element in a tuple will raise a TypeError.

my_tuple = (10, 20, 30, 40, 50)
# - Modifying an element (Not Allowed)
# my_tuple[0] = 100  # TypeError: 'tuple' object does not support item assignment


# 6. Tuple Unpacking
# -> Tuple unpacking allows you to assign tuple elements to multiple variables in a single statement.
# -> The number of variables must match the number of elements unless you use the \* operator.
my_tuple = (10, 20, 30)

# - Basic tuple unpacking
a, b, c = my_tuple
print(a)  # Output: 10
print(b)  # Output: 20
print(c)  # Output: 30


# 7. Nested Tuples
# -> A nested tuple is a tuple that contains one or more tuples as its elements.
# -> You can access nested elements using multiple indexing operations.
nested_tuple = ((1, 2, 3), (4, 5, 6), (7, 8, 9))

# - Accessing the first nested tuple
print(nested_tuple[0])  # Output: (1, 2, 3)

# - Accessing an element inside a nested tuple
print(nested_tuple[1][2])  # Output: 6
