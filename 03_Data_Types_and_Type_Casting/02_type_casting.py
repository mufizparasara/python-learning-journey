# 1. What is Type Casting?
# -> Type casting is the process of converting a variable from one data type to another.
# -> In Python, you can perform type casting using built-in functions like int(), float(), str(), etc.
# -> Type casting can be implicit (automatic) or explicit (manual).

# 2. Implicit Type Casting
# -> Implicit type casting is done automatically by Python when you perform operations between different data types
my_int = 10
my_float = 3.14
result = my_int + my_float  # Implicitly converts my_int to float
print("Result of implicit type casting:", result)  # Output: 13.14


# 3. Explicit Type Casting
# -> Explicit type casting is done manually by the programmer using built-in functions.

# Example 1: Converting int to float
my_int = 10
my_float = float(my_int)  # Explicitly converts int to float
print("Explicit type casting (int to float):", my_float)  # Output: 10.0

# Example 2: Converting float to int
my_float = 3.14
my_int = int(my_float)  # Explicitly converts float to int
print("Explicit type casting (float to int):", my_int)  # Output: 3

# Example 3: Converting int to str
my_int = 10
my_str = str(my_int)  # Explicitly converts int to str
print("Explicit type casting (int to str):", my_str)  # Output: "10"

# Example 4: Converting str to int
my_str = "10"
my_int = int(my_str)  # Explicitly converts str to int
print("Explicit type casting (str to int):", my_int)  # Output: 10

# Example 5: Converting str to float
my_str = "3.14"
my_float = float(my_str)  # Explicitly converts str to float
print("Explicit type casting (str to float):", my_float)  # Output: 3.14

# Example 6: Converting float to str
my_float = 3.14
my_str = str(my_float)  # Explicitly converts float to str
print("Explicit type casting (float to str):", my_str)  # Output: "3.14"

# Example 7: Converting bool to int
my_bool = True
my_int = int(my_bool)  # Explicitly converts bool to int
print("Explicit type casting (bool to int):", my_int)  # Output: 1

# Example 8: Converting int to bool
my_int = 0
my_bool = bool(my_int)  # Explicitly converts int to bool
print("Explicit type casting (int to bool):", my_bool)  # Output: False

# Example 9: Converting bool to str
my_bool = True
my_str = str(my_bool)  # Explicitly converts bool to str
print("Explicit type casting (bool to str):", my_str)  # Output: "True"

# Example 10: Converting str to bool
my_str = "False"
my_bool = bool(my_str)  # Explicitly converts str to bool
print("Explicit type casting (str to bool):", my_bool)  # Output: True (non-empty string is True)
