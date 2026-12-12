# 1. What is a Variable?
# -> A variable is a named location in memory that stores a value.
# -> It acts as a container for data that can be changed during the execution of a program.


# 2. Creating a Variable
# -> In Python, you can create a variable by assigning a value to it using the equals sign (=).
name = "Mufiz"
age = 25
height = 5.9


# 3. Multiple Variable Assignment
# -> You can assign values to multiple variables in a single line.
x, y, z = 10, 20, 30
name, age, height = "Mufiz", 25, 5.9


# 4. Printing the Variable
# -> You can print the value of a variable using the print() function.
print("Name:", name)
print("Age:", age)
print("Height:", height)


# 5. Local Variables
# -> Local variables are defined inside a function and can only be accessed within that function.
def print_values():
    local_name = "Mufiz"
    local_age = 25
    local_height = 5.9
    print("Local Name:", local_name)
    print("Local Age:", local_age)
    print("Local Height:", local_height)

print_values()



# 6. Global Variables
# -> Global variables are defined outside of any function and can be accessed from anywhere in the program.
global_name = "Mufiz"
global_age = 25
global_height = 5.9

def print_global_values():
    print("Global Name:", global_name)
    print("Global Age:", global_age)
    print("Global Height:", global_height)

print_global_values()


# 7. Constants
# -> Constants are variables whose values cannot be changed once assigned.
# -> In Python, there is no built-in way to define constants, but by convention, they are named in uppercase.
PI = 3.14159
GRAVITY = 9.8
SPEED_OF_LIGHT = 299792458

print("PI:", PI)
print("GRAVITY:", GRAVITY)
print("SPEED_OF_LIGHT:", SPEED_OF_LIGHT)


# 8. Dynamic Typing
# -> Python is a dynamically typed language, which means you don't have to declare the type of a variable when you create it.
# -> The type of a variable is determined at runtime based on the value assigned to it.


# 9. Variable Scope
# -> The scope of a variable refers to the region of the program where the variable can be accessed.


# 10. Variable Naming Rules
# -> 1. Variable names must start with a letter or an underscore (_).
# -> 2. Variable names can only contain letters, numbers, and underscores.
# -> 3. Variable names are case-sensitive.
# -> 4. Use descriptive names that indicate the purpose of the variable.
# -> 5. Use lowercase letters and underscores for variable names.
# -> 6. Avoid using built-in function names as variable names.
