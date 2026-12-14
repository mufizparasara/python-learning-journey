# 1. What is Dictionary?
# -> Dictionaries are built-in data structures in Python that allow you to store and manage data in key-value pairs.
# -> They are ordered, mutable, and can hold elements of different data types.
# -> Dictionaries are defined using curly braces {} with keys and values separated by colons.
# -> Each key must be unique, but values can be duplicated.
# -> Keys must be immutable and hashable, such as strings, integers, or tuples containing hashable elements.
# -> Values can contain any data type, including lists, tuples, sets, and other dictionaries.
# -> Dictionaries are useful for storing, organizing, and retrieving data using meaningful keys.
# -> Dictionaries are widely used in Data Science, APIs, JSON data, and database operations.


# 2. Creating Dictionarie
# -> You can create a dictionary by enclosing key-value pairs inside curly braces {}.
# -> Each key-value pair is separated by a comma.
# -> Keys and values are separated using a colon (:).
# -> You can also create an empty dictionary and add elements later.
# -> You can create dictionaries using the dict() constructor.

# - Creating an empty dictionary
my_dict = {}

# - Creating a dictionary with elements
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}

# - Creating a dictionary with mixed data types
mixed_dict = {"name": "Mufiz", "age": 20, "marks": 85.5, "is_student": True}

# - Creating a dictionary with duplicate values
my_dict = {"name": "Mufiz", "subject": "Python", "language": "Python"}


# 3. Accessing Dictionary Values
# -> You can access dictionary values using their corresponding keys.
# -> You can use square brackets [] to access a value.
# -> If the specified key does not exist, Python raises a KeyError.
# -> You can also use the get() method to access values safely.
my_dict = {
    "name": "Mufiz",
    "age": 20,
    "city": "Rajkot"
    }

# - Accessing values using keys
print(my_dict["name"])  # Output: Mufiz
print(my_dict["age"])   # Output: 20

# - Accessing values using get()
print(my_dict.get("city"))      # Output: Rajkot

# - Accessing a non-existing key
print(my_dict.get("country"))   # Output: None


# 4. Adding Elements to Dictionaries
# -> You can add a new key-value pair by assigning a value to a new key.
# -> If the key already exists, its value will be updated instead.
# -> Dictionaries are mutable, so you can add elements after creation.
my_dict = {
    "name": "Mufiz",
    "age": 20
    }

# - Adding a new key-value pair
my_dict["city"] = "Rajkot"
print(my_dict)                  # Output: {'name': 'Mufiz', 'age': 20, 'city': 'Rajkot'}


# 5. Updating Dictionary Values
# -> You can update an existing value by assigning a new value to its key.
# -> You can also update multiple key-value pairs using the update() method.
# -> If the key does not exist, update() adds a new key-value pair.
# -> Updating a dictionary modifies the original dictionary.
my_dict = {
    "name": "Mufiz",
    "age": 20
    }

# - Updating an existing value
my_dict["age"] = 21
print(my_dict)                  # Output: {'name': 'Mufiz', 'age': 21}


# 6. Nested Dictionaries
# -> A nested dictionary is a dictionary that contains one or more dictionaries as its values.
# -> It is useful for organizing complex and structured data.
# -> You can access nested values using multiple keys.
# -> Nested dictionaries are commonly used when working with JSON and API responses.

students = {
    "student1": {
        "name": "Mufiz",
        "age": 20,
        "marks": 85
        },
    "student2": {
        "name": "Rahul",
        "age": 21,
        "marks": 90
        }
    }

# - Accessing a nested dictionary
print(students["student1"])
print(students["student2"])

# - Accessing a nested value
print(students["student1"]["name"])  # Output: Mufiz

# - Accessing nested marks
print(students["student2"]["marks"])  # Output: 90
