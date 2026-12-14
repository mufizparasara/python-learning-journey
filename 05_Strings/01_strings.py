# 1. What is Strings?
# -> A string is a sequence of characters enclosed in either single quotes (' ') or double quotes (" ").
# -> Strings are used to represent text data in Python.
# -> Strings can contain letters, numbers, symbols, and whitespace characters.


# 2. Creating Strings
# -> You can create a string by enclosing characters in single or double quotes.
name = "Mufiz"
message = 'Hello, "Mufiz"!'
print(name)
print(message)


# 3. String Indexing
# -> Strings are indexed, meaning each character in a string has a unique position (index) starting from 0.
# -> You can access individual characters in a string using their index.
# -> Negative indexing allows you to access characters from the end of the string, with -1 being the last character.
greeting = "Hello, World!"
print(greeting[0])  # Output: H
print(greeting[-1])  # Output: !


# 4. String Slicing
# -> You can extract a substring from a string using slicing.
# -> The syntax for slicing is: string[start:end],
# -> 'start' is the index of the first character to include, and 'end' is the index of the first character to exclude.
greeting = "Hello, World!"
print(greeting[0:5])  # Output: Hello
print(greeting[7:12]) # Output: World!

# Slicing with Step
# -> You can also specify a step value in slicing, which determines the interval between characters to include in the substring.
print(greeting[0:12:2])  # Output: Hlo ol!
print(greeting[::2])     # Output: Hlo ol!
print(greeting[::-1])    # Output: !dlroW ,olleH


# 5. String length
# -> You can find the length of a string using the len() function, which returns the
# -> number of characters in the string, including spaces and special characters.
greeting = "Hello, World!"
print("Length of greeting:", len(greeting))  # Output: Length of greeting: 13


# 6. Concatenation and Repetition
# -> You can concatenate (combine) strings using the + operator and repeat strings using the * operator.
first_name = "Mufiz"
last_name = "Parasara"

full_name = first_name + " " + last_name

print(full_name)  # Output: Mufiz Parasara
print(full_name * 3)  # Output: Mufiz ParasaraMufiz ParasaraMufiz Parasara


# 7. String Immutability
# -> Strings in Python are immutable, meaning that once a string is created, it cannot be changed.
# -> However, you can create a new string based on the original string with modifications.
greeting = "Hello, World!"

print(f"Original greeting: {greeting}")
print(greeting.replace("World", "Python"))  # Output: Hello, Python!
print(f"Modified greeting: {greeting}")     # Output: Hello, World! (original string remains unchanged)


# 8. String  Membership
# -> You can check if a substring exists within a string using the 'in' keyword.
greeting = "Hello, World!"
print("World" in greeting)  # Output: True
print("Python" in greeting)  # Output: False
