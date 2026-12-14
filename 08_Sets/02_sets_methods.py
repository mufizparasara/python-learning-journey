# -> Set methods & Build-in Function



# 1. add()
# -> Adds a single element to an existing set.
# -> If the element already exists, it will not be added again.
# -> It modifies the original set.

my_set = {10, 20, 30}
my_set.add(40)
print(my_set)  # Output: {10, 20, 30, 40}


# 2. update()
# -> Adds multiple elements to an existing set.
# -> It accepts lists, tuples, sets, and other iterables.
# -> Duplicate elements are automatically ignored.
# -> It modifies the original set.

my_set = {10, 20, 30}
my_set.update([40, 50, 60])
print(my_set)  # Output: {10, 20, 30, 40, 50, 60}


# 3. remove()
# -> Removes a specific element from the set.
# -> Raises a KeyError if the specified element does not exist.
# -> It modifies the original set.

my_set = {10, 20, 30, 40}
my_set.remove(20)
print(my_set)  # Output: {10, 30, 40}


# 4. discard()
# -> Removes a specific element from the set.
# -> Does not raise an error if the specified element does not exist.
# -> It modifies the original set.

my_set = {10, 20, 30, 40}
my_set.discard(20)
print(my_set)  # Output: {10, 30, 40}


# 5. pop()
# -> Removes and returns an arbitrary element from the set.
# -> Since sets are unordered, you cannot predict which element will be removed.
# -> Raises a KeyError if the set is empty.
# -> It modifies the original set.

my_set = {10, 20, 30, 40}
removed_item = my_set.pop()
print(removed_item)  # Output: An arbitrary element
print(my_set)        # Output: Remaining elements


# 6. clear()
# -> Removes all elements from the set.
# -> After using clear(), the set becomes empty.
# -> It modifies the original set.

my_set = {10, 20, 30, 40}
my_set.clear()
print(my_set)  # Output: set()


# 7. copy()
# -> Creates a shallow copy of an existing set.
# -> Changes made to the copied set do not affect the original set.
# -> Returns a new set object.

my_set = {10, 20, 30}
new_set = my_set.copy()
new_set.add(40)
print(my_set)  # Output: {10, 20, 30}
print(new_set) # Output: {10, 20, 30, 40}
