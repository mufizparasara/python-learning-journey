# -> String Methods:

# 1. -> upper(): Converts all characters in a string to uppercase.
greeting = "hello, world!"
print(greeting.upper())             # Output: HELLO, WORLD!


# 2. -> lower(): Converts all characters in a string to lowercase.
greeting = "HELLO, WORLD!"
print(greeting.lower())             # Output: hello, world!


# 3. -> title(): Converts the first character of each word to uppercase and the rest to lowercase.
greeting = "hello, world!"
print(greeting.title())             # Output: Hello, World!


# 4. -> capitalize(): Converts the first character of the string to uppercase and the rest to lowercase.
greeting = "hello, world!"
print(greeting.capitalize())        # Output: Hello, world!


# 5. -> strip(): Removes leading and trailing whitespace characters from a string.
greeting = "   hello, world!   "
print(greeting.strip())             # Output: hello, world!


# 6. -> lstrip(): Removes leading whitespace characters from a string.
greeting = "   hello, world!   "
print(greeting.lstrip())            # Output: hello, world!


# 7. -> rstrip(): Removes trailing whitespace characters from a string.
greeting = "   hello, world!   "
print(greeting.rstrip())            # Output:    hello, world!


# 8. -> split(): Splits a string into a list of substrings based on a specified delimiter (default is whitespace).
greeting = "hello, world!"
print(greeting.split())             # Output: ['hello,', 'world!']


# 9. -> join(): Joins a list of strings into a single string using a specified delimiter.
words = ["hello", "world"]
print(" ".join(words))              # Output: hello world


# 10. -> find(): Returns the index of the first occurrence of a specified substring in a string. Returns -1 if not found.
greeting = "hello, world!"
print(greeting.find("world"))       # Output: 7


# 11. -> replace(): Replaces all occurrences of a specified substring with another substring.
greeting = "hello, world!"
print(greeting.replace("world", "Python"))  # Output: hello, Python!


# 12. -> count(): Returns the number of occurrences of a specified substring in a string.
greeting = "hello, world! hello, everyone!"
print(greeting.count("hello"))      # Output: 2


# 13. -> startswith(): Returns True if the string starts with a specified substring, otherwise False.
greeting = "hello, world!"
print(greeting.startswith("hello"))  # Output: True


# 14. -> endswith(): Returns True if the string ends with a specified substring, otherwise False.
greeting = "hello, world!"
print(greeting.endswith("world!"))  # Output: True


# 15. -> isalpha(): Returns True if all characters in the string are alphabetic, otherwise False.
greeting = "hello"
print(greeting.isalpha())          # Output: True


# 16. -> isdigit(): Returns True if all characters in the string are digits, otherwise False.
number = "12345"
print(number.isdigit())            # Output: True


# 17. -> isalnum(): Returns True if all characters in the string are alphanumeric (letters and numbers), otherwise False.
greeting = "Hello123"
print(greeting.isalnum())          # Output: True


# 18. -> islower(): Returns True if all characters in the string are lowercase, otherwise False.
greeting = "hello"
print(greeting.islower())          # Output: True


# 19. -> isupper(): Returns True if all characters in the string are uppercase, otherwise False.
greeting = "HELLO"
print(greeting.isupper())          # Output: True


# 20. -> isspace(): Returns True if all characters in the string are whitespace, otherwise False.
whitespace_string = "   "
print(whitespace_string.isspace())  # Output: True
