# 1. Introduction to File Handling
# -> File handling allows a program to store data in files and read it later.
# -> Files keep data even after the Python program has stopped.
# -> Common file types include text files, CSV files, images, and PDFs.

# - Common file operations:
# -> Create a file.
# -> Open a file.
# -> Read data from a file.
# -> Write data to a file.
# -> Close a file.

# - Syntax:
# file = open("filename.txt", "mode")


# 2. Opening a File
# -> The open() function opens a file and returns a file object.
# -> It accepts a file path and a mode.
# -> The file is opened in read mode.
# -> close() closes an opened file.
# -> Closing a file releases system resources.
file = open("sample.txt", "r")
print(file)
file.close()


# 3. The with Statement
# -> The with statement manages a file automatically.
# -> The file is closed automatically when the with block ends.
# -> This is the recommended way to work with files.
# -> The file is automatically closed after the block.
# -> This example requires sample.txt to exist.

with open("sample.txt", "r") as file:
    content = file.read()
    print(content)


# 4. Important Points
# -> open() opens a file and returns a file object.
# -> close() closes a file manually.
# -> with open() closes the file automatically.
# -> Use a correct path and mode when opening a file.
# -> Prefer with open() for normal file operations.
