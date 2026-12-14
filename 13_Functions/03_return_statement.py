# 1. Return Statement
# -> return sends a result from a function back to the caller.
# -> The returned value can be stored or used in an expression.
# -> A return statement ends the function immediately.
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
# Output:
# 30


# 2. Difference Between print() and return
# -> print() displays a value on the screen.
# -> return sends a value back so the program can use it.
def using_print(a, b):
    print(a + b)

def using_return(a, b):
    return a + b

answer = using_return(5, 3)
print(answer * 2)
# Output:
# 16


# 3. Function Without an Explicit Return
# -> If a function does not return a value, Python returns None.
def show_message():
    print("Hello")

result = show_message()
print(result)
# Output:
# Hello
# None


# 4. Returning Multiple Values
# -> A function can return more than one value.
# -> Python packs multiple returned values into a tuple.
def calculate(a, b):
    total = a + b
    difference = a - b
    return total, difference

result = calculate(10, 4)
print(result)
# Output:
# (14, 6)


# 5. Unpacking Multiple Return Values
# -> Assign returned values to separate variables.
def get_student():
    return "Mufiz", 20, 85

name, age, marks = get_student()

print(name)
print(age)
print(marks)
# Output:
# Mufiz
# 20
# 85


# 6. Returning a Value for Further Calculation
# -> Returned values can be used in other calculations.
def square(number):
    return number ** 2

result = square(5) + 10
print(result)
# Output:
# 35


# 7. Important Points
# -> return sends a result back to the caller.
# -> Code after return in the same execution path is not run.
# -> A function without return explicitly returns None.
# -> Multiple values are returned as a tuple.
# -> Use print() to display; use return() to provide a result.
