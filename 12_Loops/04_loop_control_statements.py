#  1. Loop Control Statements
# -> Loop control statements change the normal execution of a loop.
# -> Python provides break, continue, and pass.


# 2 -> break Statement
# -> The break statement immediately terminates the loop.

for i in range(1, 6):
    if i == 3:
        break
    print(i)
# Output:
# 1
# 2


# 3 -> continue Statement
# -> The continue statement skips the current iteration and moves to the next iteration.

for i in range(1, 6):
    if i == 3:
        continue
    print(i)
# Output:
# 1
# 2
# 4
# 5



# 4 -> pass Statement
# -> The pass statement does nothing.
# -> It is used as a placeholder when a statement is required syntactically.

for i in range(1, 4):
    if i == 2:
        pass


# 5. Important Points
# -> break: Terminates the loop immediately.
# -> continue: Skips the current iteration.
# -> pass: Does nothing; acts as a placeholder.
