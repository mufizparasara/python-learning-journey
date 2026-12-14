# -> Tuple Methods & Built-in Functions:



# 1. count() -> The count() method is used to count the number of occurrences of a specified element in a tuple.
my_tuple = (1, 2, 3, 2, 4, 2)
count_of_element = my_tuple.count(2)  # Count the occurrences of 2
print(count_of_element)  # Output: 3


# 2. index() -> The index() method is used to find the index of the first occurrence of a specified element in a tuple.
my_tuple = (10, 20, 30, 20, 40)
index_of_element = my_tuple.index(20)  # Find the first occurrence of 20
print(index_of_element)  # Output: 1


# 3. len() -> The len() function is used to get the total number of elements in a tuple.
my_tuple = (10, 20, 30, 40, 50)
print(len(my_tuple))  # Output: 5


# 4. max() -> The max() function is used to find the largest element in a tuple.
my_tuple = (10, 50, 30, 20, 40)
print(max(my_tuple))  # Output: 50


# 5. min() -> The min() function is used to find the smallest element in a tuple.
my_tuple = (10, 50, 30, 20, 40)
print(min(my_tuple))  # Output: 10


# 6. sum() -> The sum() function is used to calculate the total of all numeric elements in a tuple.
my_tuple = (10, 20, 30, 40, 50)
print(sum(my_tuple))  # Output: 150


# 7. sorted() -> The sorted() function is used to sort the elements of a tuple in ascending order by default. It returns a list, not a tuple.
my_tuple = (30, 10, 40, 20, 50)
sorted_tuple = sorted(my_tuple)
print(sorted_tuple)  # Output: [10, 20, 30, 40, 50]


# 8. tuple() -> The tuple() constructor is used to create a tuple from an iterable such as a list, string, or set.
my_list = [1, 2, 3, 4, 5]
my_tuple = tuple(my_list)
print(my_tuple)  # Output: (1, 2, 3, 4, 5)


# 9. any() -> The any() function returns True if at least one element in a tuple is True.
my_tuple = (0, False, 10, 0)
print(any(my_tuple))  # Output: True


# 10. all() -> The all() function returns True if all elements in a tuple are True.
my_tuple = (10, 20, 30, 40)
print(all(my_tuple))  # Output: True


# 11. reversed() -> The reversed() function returns an iterator that accesses tuple elements in reverse order.
my_tuple = (1, 2, 3, 4, 5)
reversed_tuple = tuple(reversed(my_tuple))
print(reversed_tuple)  # Output: (5, 4, 3, 2, 1)


# 12. enumerate() -> The enumerate() function returns an iterator containing the index and value of each tuple element.
my_tuple = ("Python", "SQL", "Java")
for index, value in enumerate(my_tuple):
    print(index, value)
# Output:
# 0 Python
# 1 SQL
# 2 Java


# 13. zip() -> The zip() function combines elements from multiple iterables based on their corresponding positions.
names = ("Mufiz", "Ali", "Ahmed")
ages = (20, 21, 22)

result = tuple(zip(names, ages))
print(result)  # Output: (('Mufiz', 20), ('Ali', 21), ('Ahmed', 22))
