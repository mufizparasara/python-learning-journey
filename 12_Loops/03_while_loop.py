# 1. while Loop
# -> A while loop executes a block of code as long as its condition is True.
# -> The condition is checked before every iteration.
# -> You must update the variable to avoid an infinite loop when necessary.
# -> A while loop is useful when the number of iterations is not known in advance.

# - Syntax:
# while condition:
#     statement

# 2. Printing numbers using while loop
i = 1

while i <= 5:
    print(i)
    i += 1
# Output:
# 1
# 2
# 3
# 4
# 5


# 3. Using while loop with else
# -> The else block executes when the while condition becomes False.
# -> It does not execute if the loop is terminated using break.
i = 1

while i <= 3:
    print(i)
    i += 1
else:
    print("Loop completed.")
# Output:
# 1
# 2
# 3
# Loop completed.


# 4. Nested while Loop
# -> A nested while loop means placing one while loop inside another while loop.
# -> The outer loop controls the execution of the inner loop.
# -> The inner loop completes all its iterations for every iteration of the outer loop.
# -> Nested while loops are useful for patterns, tables, and multidimensional data.

# - Syntax:
# while condition1:
#     while condition2:
#         statement

# - Basic example
i = 1

while i <= 3:
    j = 1

    while j <= 2:
        print(i, j)
        j += 1

    i += 1
# Output:
# 1 1
# 1 2
# 2 1
# 2 2
# 3 1
# 3 2
