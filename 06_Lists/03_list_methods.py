# -> List Methods:



# 1. append() -> The append() method is used to add a single element to the end of a list.
my_list = [1, 2, 3]
my_list.append(4)
print(my_list)  # Output: [1, 2, 3, 4]


# 2. extend() -> The extend() method is used to add multiple elements to the end of a list.
my_list = [1, 2, 3]
my_list.extend([4, 5, 6])
print(my_list)  # Output: [1, 2, 3, 4, 5, 6]


# 3. insert() -> The insert() method is used to add an element at a specific index in a list.
my_list = [1, 2, 3]
my_list.insert(1, 1.5)  # Insert 1.5 at index 1
print(my_list)  # Output: [1, 1.5, 2, 3]


# 4. remove() -> The remove() method is used to remove the first occurrence of a specified element from a list.
my_list = [1, 2, 3, 2]
my_list.remove(2)  # Remove the first occurrence of 2
print(my_list)  # Output: [1, 3, 2]


# 5. pop() -> The pop() method is used to remove and return an element at a specified index from a list.
my_list = [1, 2, 3]
popped_element = my_list.pop(1)  # Remove and return the element at index 1
print(popped_element)  # Output: 2
print(my_list)  # Output: [1, 3]


# 6. index() -> The index() method is used to find the index of the first occurrence of a specified element in a list.
my_list = [1, 2, 3, 2]
index_of_element = my_list.index(2)  # Find the index of the first occurrence of 2
print(index_of_element)  # Output: 1


# 7. count() -> The count() method is used to count the number of occurrences of a specified element in a list.
my_list = [1, 2, 3, 2]
count_of_element = my_list.count(2)  # Count the occurrences of 2
print(count_of_element)  # Output: 2


# 8. sort() -> The sort() method is used to sort the elements of a list in ascending order by default.
my_list = [3, 1, 4, 2]
my_list.sort()  # Sort the list in ascending order
print(my_list)  # Output: [1, 2, 3, 4]


# 9. reverse() -> The reverse() method is used to reverse the order of elements in a list.
my_list = [1, 2, 3, 4]
my_list.reverse()  # Reverse the order of elements
print(my_list)  # Output: [4, 3, 2, 1]


# 10. clear() -> The clear() method is used to remove all elements from a list.
my_list = [1, 2, 3, 4]
my_list.clear()  # Remove all elements from the list
print(my_list)  # Output: []


# 11. copy() -> The copy() method is used to create a shallow copy of a list.
my_list = [1, 2, 3, 4]
copied_list = my_list.copy()  # Create a shallow copy of the list
print(copied_list)  # Output: [1, 2, 3, 4]


# 12. list() -> The list() constructor is used to create a new list from an iterable (e.g., another list, tuple, or string).
my_tuple = (1, 2, 3)
my_list = list(my_tuple)  # Create a new list from the tuple
print(my_list)  # Output: [1, 2, 3]


# 13. len() -> The len() function is used to get the number of elements in a list.
my_list = [1, 2, 3, 4]
print(len(my_list))  # Output: 4
