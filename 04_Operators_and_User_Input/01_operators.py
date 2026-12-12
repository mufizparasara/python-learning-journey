# 1. What is Operators?
# -> Operators are special symbols that perform operations on one or more operands (values or variables).
# -> Python has several types of operators, including:
#    - Arithmetic Operators: +, -, *, /, %, **, //
#    - Comparison Operators: ==, !=, >, <, >=, <=
#    - Assignment Operators: =, +=, -=, *=, /=, %=, **=, //=
#    - Logical Operators: and, or, not
#    - Membership Operators: in, not in
#    - Identity Operators: is, is not
#    - Bitwise Operators: &, |, ^, ~, <<, >>


# 2. Arithmetic Operators
# -> Arithmetic operators are used to perform mathematical operations on numeric values.
num1 = 10
num2 = 3

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
modulus = num1 % num2
exponentiation = num1 ** num2
floor_division = num1 // num2

print("Addition:", addition)               # Output: 13
print("Subtraction:", subtraction)         # Output: 7
print("Multiplication:", multiplication)   # Output: 30
print("Division:", division)               # Output: 3.3333333333333335
print("Modulus:", modulus)                 # Output: 1
print("Exponentiation:", exponentiation)   # Output: 1000
print("Floor Division:", floor_division)   # Output: 3


# 3. Comparison Operators
# -> Comparison operators are used to compare two values and return a boolean result (True or False).
a = 10
b = 20

print("Equal to (==):", a == b)             # Output: False
print("Not equal to (!=):", a != b)         # Output: True
print("Greater than (>):", a > b)           # Output: False
print("Less than (<):", a < b)              # Output: True
print("Greater than or equal to (>=):", a >= b)  # Output: False
print("Less than or equal to (<=):", a <= b)     # Output: True


# 3. Assignment Operators
# -> Assignment operators are used to assign values to variables and can also perform operations on the assigned values.
x = 5
y = 10

print("x =", x)      # Output: x = 5
print("y =", y)      # Output: y = 10

x += y     # Equivalent to x = x + y
print("x after +=:", x)   # Output: x after +=: 15

x -= y     # Equivalent to x = x - y
print("x after -=:", x)   # Output: x after -=: 5

x *= y     # Equivalent to x = x * y
print("x after *=:", x)   # Output: x after *=: 50

x /= y     # Equivalent to x = x / y
print("x after /=:", x)   # Output: x after /=: 5.0

x %= y     # Equivalent to x = x % y
print("x after %=:", x)   # Output: x after %=: 5.

x **= y     # Equivalent to x = x ** y
print("x after **=:", x)   # Output: x after **=: 9765625.0

x //= y     # Equivalent to x = x // y
print("x after //=:", x)   # Output: x after //=: 9765625.0


# 4. Logical Operators
# -> Logical operators are used to combine conditional statements and return a boolean result (True or False).
p = True
q = False

print("Logical AND (and):", p and q)   # Output: False
print("Logical OR (or):", p or q)      # Output: True
print("Logical NOT (not):", not p)     # Output: False
print("Logical NOT (not):", not q)     # Output: True


# 5. Membership Operators
# -> Membership operators are used to test whether a value is present in a sequence (like a list, tuple, or string).
my_list = [1, 2, 3, 4, 5]
print("3 in my_list:", 3 in my_list)         # Output: True
print("6 in my_list:", 6 in my_list)         # Output: False
print("3 not in my_list:", 3 not in my_list) # Output: False
print("6 not in my_list:", 6 not in my_list) # Output: True


# 6. Identity Operators
# -> Identity operators are used to compare the memory locations of two objects.
x = [1, 2, 3]
y = [1, 2, 3]
z = x

print("x is y:", x is y)     # Output: False
print("x is z:", x is z)     # Output: True
print("x is not y:", x is not y)  # Output: True
print("x is not z:", x is not z)  # Output: False


# 7. Bitwise Operators
# -> Bitwise operators are used to perform bit-level operations on integers.
a = 10  # Binary: 1010
b = 6   # Binary: 0110

print("Bitwise AND (&):", a & b)    # Output: 2 (Binary: 0010)
print("Bitwise OR (|):", a | b)     # Output: 14 (Binary: 1110)
print("Bitwise XOR (^):", a ^ b)    # Output: 12 (Binary: 1100)
print("Bitwise NOT (~a):", ~a)      # Output: -11 (Binary: ...1010)
print("Left Shift (a << 1):", a << 1)  # Output: 20 (Binary: 10100)
print("Right Shift (a >> 1):", a >> 1) # Output: 5 (Binary: 101)
