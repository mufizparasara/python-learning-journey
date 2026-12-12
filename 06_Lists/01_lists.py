# 1. What is Lists?
# -> Lists are a built-in data structure in Python that allows you to store and manage a collection of items.
# -> They are ordered, mutable, and can hold elements of different data types.
# -> Lists are defined using square brackets [] and can contain elements such as numbers, strings, or even other lists.
# -> Lists are versatile and widely used in Python programming for various tasks, including data manipulation, storage, and organization.


# 2. Creating Lists
# -> You can create a list by enclosing elements in square brackets, separated by commas.
# -> You can also create an empty list and add elements later using the append() method.

# - Creating empty list
my_list = []

# - Creating a list with elements
my_list = [1, 2, 3, 4, 5]

# - Creating a list with mixed data types
mixed_list = [1, "Hello", 3.14, True]


# 3. Accessing List Elements
# -> You can access individual elements in a list using their index, which starts at 0 for the first element.
# -> You can also use negative indexing to access elements from the end of the list.

print(my_list[0])  # Output: 1
print(my_list[-1])  # Output: 5


# 4. Modifying Lists
# -> Lists are mutable, which means you can change their elements after creation.

# - Modifying an element
my_list[0] = 10
print(my_list)  # Output: [10, 2, 3, 4, 5]
