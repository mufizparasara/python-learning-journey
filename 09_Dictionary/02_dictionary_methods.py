# -> Dictionary Methods & Build-in Function



# 1. keys() -> The keys() method is used to return all keys present in a dictionary.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
print(my_dict.keys())  # Output: dict_keys(['name', 'age', 'city'])


# 2. values() -> The values() method is used to return all values present in a dictionary.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
print(my_dict.values())  # Output: dict_values(['Mufiz', 20, 'Rajkot'])


# 3. items() -> The items() method is used to return all key-value pairs as tuples.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
print(my_dict.items())  # Output: dict_items([('name', 'Mufiz'), ('age', 20), ('city', 'Rajkot')])


# 4. get() -> The get() method is used to access the value of a specified key without raising a KeyError if the key does not exist.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
print(my_dict.get("name"))  # Output: Mufiz
print(my_dict.get("country", "Unknown"))  # Output: Unknown


# 5. update() -> The update() method is used to add new key-value pairs or update existing values in a dictionary.
my_dict = {"name": "Mufiz", "age": 20}
my_dict.update({"age": 21, "city": "Rajkot"})
print(my_dict)  # Output: {'name': 'Mufiz', 'age': 21, 'city': 'Rajkot'}


# 6. pop() -> The pop() method is used to remove a specified key and return its corresponding value.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
removed_value = my_dict.pop("age")
print(removed_value)  # Output: 20
print(my_dict)  # Output: {'name': 'Mufiz', 'city': 'Rajkot'}


# 7. popitem() -> The popitem() method is used to remove and return the last inserted key-value pair from a dictionary.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
removed_item = my_dict.popitem()
print(removed_item)  # Output: ('city', 'Rajkot')
print(my_dict)  # Output: {'name': 'Mufiz', 'age': 20}


# 8. setdefault() -> The setdefault() method is used to return the value of a specified key.
# - If the key does not exist, it inserts the key with the given default value.
my_dict = {"name": "Mufiz", "age": 20}
value = my_dict.setdefault("city", "Rajkot")
print(value)  # Output: Rajkot
print(my_dict)  # Output: {'name': 'Mufiz', 'age': 20, 'city': 'Rajkot'}


# 9. copy() -> The copy() method is used to create a shallow copy of an existing dictionary.
my_dict = {"name": "Mufiz", "age": 20}
copied_dict = my_dict.copy()
print(copied_dict)  # Output: {'name': 'Mufiz', 'age': 20}


# 10. clear() -> The clear() method is used to remove all key-value pairs from a dictionary.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
my_dict.clear()
print(my_dict)  # Output: {}


# 11. fromkeys() -> The fromkeys() method is used to create a new dictionary with specified keys and a common default value.
keys = ["name", "age", "city"]
my_dict = dict.fromkeys(keys, "Unknown")
print(my_dict)  # Output: {'name': 'Unknown', 'age': 'Unknown', 'city': 'Unknown'}


# 12. len() -> The len() function is used to return the total number of key-value pairs in a dictionary.
my_dict = {"name": "Mufiz", "age": 20, "city": "Rajkot"}
print(len(my_dict))  # Output: 3
