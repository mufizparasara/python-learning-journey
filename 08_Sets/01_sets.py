# 1. What is Set?
# -> A Set is a built-in data structure in Python used to store a collection of unique items.
# -> Sets are unordered, meaning they do not maintain a fixed position or indexing.
# -> Sets are mutable, meaning you can add or remove elements after creation.
# -> Sets do not allow duplicate values. Duplicate elements are automatically removed.
# -> Sets can store elements of different data types, such as integers, strings, and floats.
# -> Sets do not support indexing or slicing because they are unordered.
# -> Sets are useful for removing duplicate values and performing mathematical set operations.


# 2. Creating Sets
# -> You can create a set by placing elements inside curly braces {} separated by commas.
# -> You can also create an empty set using set().
# -> Empty curly braces {} create an empty dictionary, not a set.
# -> You can create a set using the set() constructor with an iterable such as a list or tuple.
# -> Duplicate values are automatically removed when creating a set.

# - Creating a  empty set
my_set = set()
print(my_set)

# - Creating a set with elements
my_set = {1, 2, 3, 4, 5}
print(my_set)

# - Creating a set with mixed data type
mixed_set = {"Mufiz", 20, "IT"}
print(mixed_set)

# - Creating a set with duplicate value
duplicate_set = {1, 2, 3, 1, 2, 3}
print(duplicate_set)        # -> Sets cannot contain duplicate values.


# 2. Accessing Sets Elements
my_set = {1, 2, 3, 4, 5, 6, 7, 8, 9, 0}
# my_set[0] -> Cannot access elements by index, Element’s order doesn’t matter
print(my_set)


# 3. len() -> The len() function is used to get the total number of elements in a Sets.
my_set = {1, 2, 3, 4, 5, 6, 7, 8, 9, 0}
print(len(my_set))
