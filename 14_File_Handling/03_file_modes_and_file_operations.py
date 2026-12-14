# 1. File Modes
# -> A file mode tells Python how a file will be used.
# -> The mode is passed as the second argument to open().


# 2. Read Mode ("r")
# -> Opens an existing file for reading.
# -> Raises FileNotFoundError if the file does not exist.
with open("sample.txt", "r") as file:
    print(file.read())


# 3. Write Mode ("w")
# -> Opens a file for writing.
# -> Creates the file if it does not exist.
# -> Replaces the existing content if the file already exists.
with open("output.txt", "w") as file:
    file.write("New content")


# 4. Append Mode ("a")
# -> Opens a file to add content at the end.
# -> Creates the file if it does not exist.
# -> Does not remove existing content.
with open("output.txt", "a") as file:
    file.write("\nAdded content")


# 5. Exclusive Creation Mode ("x")
# -> Creates a new file.
# -> Raises FileExistsError if the file already exists.
with open("new_file.txt", "x") as file:
    file.write("This file was created.")


# 6. Read and Write Modes
# -> The + symbol adds the other operation to a mode.
# -> r+ : read and write; file must already exist.
# -> w+ : read and write; creates or truncates the file.
# -> a+ : read and append; creates the file if needed.
# -> Be aware of the current file position when switching between reading and writing.
with open("output.txt", "r+") as file:
    content = file.read()
    print(content)
    file.write("\nUpdated content")


# 7. File Mode Summary
# -> r  : read; file must exist.
# -> w  : write; creates or overwrites.
# -> a  : append; creates if missing.
# -> x  : create new; fails if it already exists.
# -> r+ : read and write; file must exist.
# -> w+ : read and write; creates or overwrites.
# -> a+ : read and append; creates if missing.


# 8. Handling Common File Errors
# -> Use try-except to handle expected file errors.
# -> FileNotFoundError occurs when a requested file is missing.
# -> PermissionError occurs when access is not allowed.
# -> FileExistsError occurs when exclusive creation finds an existing file.
try:
    with open("missing.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("The file does not exist.")
except PermissionError:
    print("You do not have permission to access this file.")
       
# Output (if missing.txt does not exist):
# The file does not exist.


# 9. Checking Whether a File Exists
# -> pathlib provides an easy way to check whether a path exists.
# -> More pathlib operations are covered in File 5.
from pathlib import Path

file_path = Path("sample.txt")
print(file_path.exists())
# Output depends on whether sample.txt exists.


# 10. Important Points
# -> Choose a mode based on the operation you need.
# -> Be careful: "w" permanently replaces existing file content.
# -> Use "x" when you only want to create a new file.
# -> Use try-except to handle common file errors.
# -> Do not assume a file exists; check or handle the error.
