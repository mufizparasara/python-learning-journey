# 1. File and Directory Operations
# -> Python can create, inspect, rename, move, and delete files.
# -> It can also create and inspect directories.
# -> pathlib is the recommended modern way to work with paths.


# 2. Introduction to pathlib
# -> pathlib provides the Path class for working with file paths.
# -> Path objects work across Windows, macOS, and Linux.
from pathlib import Path

file_path = Path("notes.txt")
folder_path = Path("documents")

print(file_path.name)
print(file_path.suffix)
print(file_path.stem)
# Output:
# notes.txt
# .txt
# notes


# 3. Checking Whether a Path Exists
# -> exists() checks whether a file or directory exists.
# -> is_file() checks whether it is a file.
# -> is_dir() checks whether it is a directory.
path = Path("notes.txt")

print(path.exists())
print(path.is_file())
print(path.is_dir())


# 4. Creating a Directory
# -> mkdir() creates a directory.
# -> parents=True creates missing parent directories.
# -> exist_ok=True avoids an error if the directory already exists.
# -> Creates a folder named data if it does not exist.

folder = Path("data")
folder.mkdir(exist_ok=True)


# 5. Creating Parent Directories
folder = Path("project/data/raw")
folder.mkdir(parents=True, exist_ok=True)


# 6. Listing Directory Contents
# -> iterdir() returns the items directly inside a directory.
folder = Path(".")

for item in folder.iterdir():
    print(item.name)


# 7. Reading and Writing with pathlib
# -> write_text() writes text to a file.
# -> read_text() reads the complete text from a file.
# -> write_text() replaces existing file content.

path = Path("message.txt")
path.write_text("Learning pathlib in Python.")

content = path.read_text()
print(content)
# Output:
# Learning pathlib in Python.


# 8. Renaming a File
# -> rename() changes the file or directory name.
# -> The source path must exist.

old_path = Path("message.txt")
new_path = Path("new_message.txt")

if old_path.exists():
    old_path.rename(new_path)

