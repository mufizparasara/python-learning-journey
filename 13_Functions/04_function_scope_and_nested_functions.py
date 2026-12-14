# 1. Variable Scope
# -> Scope is the part of a program where a variable can be accessed.
# -> The main types covered here are local and global scope.


# 2. Local Variables
# -> A local variable is created inside a function.
# -> It can normally be accessed only inside that function.
def show_number():
    number = 10
    print(number)       # -> print(number) outside the function would cause a NameError.

show_number()
# Output:
# 10


# 3. Global Variables
# -> A global variable is created outside functions.
# -> It can be read inside a function.
message = "Hello"

def show_message():
    print(message)

show_message()
# Output:
# Hello


# 4. global Keyword
# -> Use global when you need to assign to a global variable inside a function.
count = 0

def increase_count():
    global count
    count += 1

increase_count()
print(count)
# Output:
# 1


# 5. Nested Functions
# -> A nested function is a function defined inside another function.
# -> The inner function can be called from the outer function.
def outer_function():
    def inner_function():
        print("Inside the inner function")

    inner_function()

outer_function()
# Output:
# Inside the inner function


# 6. Accessing Variables from an Outer Function
# -> An inner function can read variables from its enclosing function.
def greet():
    name = "Mufiz"

    def show_name():
        print(name)

    show_name()

greet()
# Output:
# Mufiz


# 7. nonlocal Keyword
# -> nonlocal allows an inner function to reassign a variable
#    from its nearest enclosing function scope.
def counter():
    count = 0

    def increase():
        nonlocal count
        count += 1

    increase()
    increase()
    print(count)

counter()
# Output:
# 2


# 8. Important Points
# -> Local variables belong to the function where they are created.
# -> Global variables are defined outside functions.
# -> global allows assignment to a global variable.
# -> Nested functions are functions inside other functions.
# -> nonlocal allows assignment to a variable in an enclosing function.
