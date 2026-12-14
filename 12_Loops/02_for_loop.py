# 1. What is 'for' Loop
# -> A for loop is used to iterate over a sequence of elements.
# -> It can iterate over strings, lists, tuples, sets, and dictionaries.
# -> The loop executes once for each element in the sequence.
# -> The range() function is commonly used to generate a sequence of numbers.

# -> Syntax:
# for variable in sequence:
#     statement

# -> Printing numbers using for loop
for i in range(1, 6):
    print(i)
# Output:
# 1
# 2
# 3
# 4
# 5

# 2. Using range()
# -> range(start, stop, step)
# -> start: Starting number (default is 0).
# -> stop: Ending limit (not included).
# -> step: Difference between numbers (default is 1).

for i in range(2, 11, 2):
    print(i)
# Output:
# 2
# 4
# 6
# 8
# 10


# 3. Using for loop with else
# -> The else block executes when the loop finishes normally.
# -> It does not execute if the loop is terminated using break.

for i in range(3):
    print(i)
else:
    print("Loop completed.")
# Output:
# 0
# 1
# 2
# Loop completed.


# 4. Nested for Loop
# -> A nested for loop means placing one for loop inside another for loop.
# -> The outer loop controls the number of iterations of the inner loop.
# -> The inner loop executes completely for every iteration of the outer loop.
# -> Nested loops are useful for working with tables, matrices, patterns, and multidimensional data.

# -> Syntax:
# for variable1 in sequence1:
#     for variable2 in sequence2:
#         statement


# -> Basic example
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)
# Output:
# 1 1
# 1 2
# 2 1
# 2 2
# 3 1
# 3 2


# -> Printing a multiplication table
for i in range(1, 3):
    for j in range(1, 4):
        print(i, "x", j, "=", i * j)

# Output:
# 1 x 1 = 1
# 1 x 2 = 2
# 1 x 3 = 3
# 2 x 1 = 2
# 2 x 2 = 4
# 2 x 3 = 6


# -> Printing a simple pattern
for i in range(1, 4):
    for j in range(i):
        print("*", end=" ")
    print()
# Output:
# *
# * *
# * * *
