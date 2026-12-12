# 1. List Slicing
# -> List slicing allows you to extract a portion of a list by specifying a range of indices
# -> The syntax for slicing is list[start:end]
# -> start is the index of the first element to include, and end is the index of the first element to exclude.

# - Slicing a list
my_list = [10, 20, 30, 40, 50]

# - Extracting elements from index 1 to 3 (excluding index 3)
sliced_list = my_list[1:3]  # Output: [20, 30]
print(sliced_list)

# - Extracting elements from the beginning to index 2 (excluding index 2)
sliced_list = my_list[:2]  # Output: [10, 20]
print(sliced_list)

# - Extracting elements from index 2 to the end of the list
sliced_list = my_list[2:]  # Output: [30, 40, 50]
print(sliced_list)


# 2. Slicing with Step
# -> You can also specify a step value to skip elements while slicing.
# -> The syntax for slicing with step is list[start:end:step]

# - Extracting every second element from index 0 to 4 (excluding index 4)
sliced_list = my_list[0:4:2]  # Output: [10, 30]
print(sliced_list)

# - Extracting every second element from the entire list
sliced_list = my_list[::2]  # Output: [10, 30, 50]
print(sliced_list)


# 3. Reversing a List
# -> You can reverse a list using slicing with a negative step value.
# - Reversing the entire list
reversed_list = my_list[::-1]  # Output: [50, 40, 30, 20, 10]
print(reversed_list)


# 4. List Indexing
# -> List indexing allows you to access individual elements in a list using their index.
# -> You can use both positive and negative indexing to access elements.

# - Accessing the first element using positive indexing
first_element = my_list[0]  # Output: 10
print(first_element)

# - Accessing the last element using negative indexing
last_element = my_list[-1]  # Output: 50
print(last_element)

# - Accessing the second-to-last element using negative indexing
second_last_element = my_list[-2]  # Output: 40
print(second_last_element)

# - Accessing an element using a variable index
index = 2
variable_element = my_list[index]  # Output: 30
print(variable_element)
