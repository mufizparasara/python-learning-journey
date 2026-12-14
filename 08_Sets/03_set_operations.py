# -> Set operation



# 1. union()
# -> Returns a new set containing all unique elements from two or more sets.
# -> Duplicate elements are automatically removed.
# -> The original sets remain unchanged.
# -> You can also use the | operator.

A = {10, 20, 30}
B = {30, 40, 50}
print(A.union(B))  # Output: {10, 20, 30, 40, 50}


# 2. intersection()
# -> Returns a new set containing only the common elements.
# -> It identifies elements that exist in both sets.
# -> The original sets remain unchanged.
# -> You can also use the & operator.

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
print(A.intersection(B))  # Output: {30, 40}


# 3. difference()
# -> Returns a new set containing elements present in the first set but not in the second.
# -> The order of sets matters.
# -> The original sets remain unchanged.
# -> You can also use the - operator.

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
print(A.difference(B))  # Output: {10, 20}


# 4. symmetric_difference()
# -> Returns a new set containing elements present in either set, but not in both.
# -> Common elements are excluded.
# -> The original sets remain unchanged.
# -> You can also use the ^ operator.

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
print(A.symmetric_difference(B))  # Output: {10, 20, 50, 60}


# 5. intersection_update()
# -> Updates the original set with only the common elements.
# -> Removes elements that are not present in the other set.
# -> It modifies the original set.
# -> It does not return a new set.

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
A.intersection_update(B)
print(A)  # Output: {30, 40}


# 6. difference_update()
# -> Removes elements from the original set that are present in another set.
# -> Keeps only the elements that are unique to the original set.
# -> It modifies the original set.
# -> It does not return a new set.

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
A.difference_update(B)
print(A)  # Output: {10, 20}


# 7. symmetric_difference_update()
# -> Updates the original set with elements present in either set, but not both.
# -> Removes all common elements.
# -> It modifies the original set.
# -> It does not return a new set.

A = {10, 20, 30, 40}
B = {30, 40, 50, 60}
A.symmetric_difference_update(B)
print(A)  # Output: {10, 20, 50, 60}


# 8. issubset()
# -> Checks whether all elements of one set exist in another set.
# -> Returns True if the set is a subset; otherwise, False.
# -> You can also use the <= operator.

A = {10, 20}
B = {10, 20, 30, 40}
print(A.issubset(B))  # Output: True


# 9. issuperset()
# -> Checks whether a set contains all elements of another set.
# -> Returns True if the set is a superset; otherwise, False.
# -> You can also use the >= operator.

A = {10, 20, 30, 40}
B = {10, 20}
print(A.issuperset(B))  # Output: True


# 10. isdisjoint()
# -> Checks whether two sets have no common elements.
# -> Returns True if the sets have no common elements.
# -> Returns False if at least one common element exists.

A = {10, 20, 30}
B = {40, 50, 60}
print(A.isdisjoint(B))  # Output: True
